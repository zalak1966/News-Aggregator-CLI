
import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import date

from news_aggregator.fetcher import fetch_news
from news_aggregator.deduplicator import remove_duplicates
from news_aggregator.storage import (
    save_json,
    load_json,
    save_database
)


# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------

st.set_page_config(
    page_title="NewsHub | News Aggregator",
    page_icon="📰",
    layout="wide"
)


# -------------------------------------------------
# LOAD CUSTOM CSS
# -------------------------------------------------

try:
    with open("style.css", "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    st.warning("style.css file not found.")


# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------

if "articles" not in st.session_state:
    st.session_state.articles = load_json() or []

if "last_keyword" not in st.session_state:
    st.session_state.last_keyword = ""

if "fetch_message" not in st.session_state:
    st.session_state.fetch_message = ""


# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------

def get_source(article):
    """Get source name from an article."""
    source = article.get("source", "Unknown Source")

    if isinstance(source, dict):
        return source.get("name", "Unknown Source")

    return source or "Unknown Source"


def get_date(article):
    """Get publication date from an article."""
    return article.get("publishedAt", "") or ""


def filter_articles(article_list, keyword, source, selected_date):
    """Apply keyword, source and date filters."""

    filtered = article_list

    # Keyword filter
    if keyword.strip():
        search_text = keyword.strip().lower()

        filtered = [
            article for article in filtered
            if search_text in (
                str(article.get("title", "")) + " " +
                str(article.get("description", "")) + " " +
                str(article.get("content", ""))
            ).lower()
        ]

    # Source filter
    if source != "All Sources":
        filtered = [
            article for article in filtered
            if get_source(article) == source
        ]

    # Date filter
    if selected_date:
        date_text = selected_date.strftime("%Y-%m-%d")

        filtered = [
            article for article in filtered
            if get_date(article).startswith(date_text)
        ]

    return filtered


# -------------------------------------------------
# WEBSITE HEADER
# -------------------------------------------------

st.title("📰 NewsHub")

st.caption(
    "Your daily destination for news from multiple sources."
)

st.divider()


# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------

st.sidebar.title("News Controls")

st.sidebar.subheader("Search News")

search_keyword = st.sidebar.text_input(
    "Search for news",
    placeholder="e.g. Artificial Intelligence"
)

fetch_button = st.sidebar.button(
    "🔍 Fetch Latest News",
    use_container_width=True
)


# -------------------------------------------------
# FETCH NEWS
# -------------------------------------------------

if fetch_button:

    if not search_keyword.strip():

        st.sidebar.warning("Please enter a search keyword.")

    else:

        with st.spinner(
            f"Fetching news about {search_keyword}..."
        ):

            try:

                new_articles = fetch_news(search_keyword.strip())

                if new_articles:

                    # Remove duplicates from new search results
                    new_articles = remove_duplicates(new_articles)

                    # REPLACE previous results with new results
                    st.session_state.articles = new_articles

                    # Remember the current search
                    st.session_state.last_keyword = search_keyword.strip()

                    # Save latest articles
                    save_json(st.session_state.articles)
                    save_database(st.session_state.articles)

                    st.session_state.fetch_message = (
                        f"{len(new_articles)} articles received "
                        f"for '{search_keyword}'."
                    )

                else:

                    # Clear old results when the new search returns nothing
                    st.session_state.articles = []
                    st.session_state.last_keyword = search_keyword.strip()
                    st.session_state.fetch_message = (
                        f"No articles found for '{search_keyword}'."
                    )

            except Exception as error:

                st.sidebar.error(
                    f"Error fetching news: {error}"
                )


# Display fetch message
if st.session_state.fetch_message:
    st.sidebar.success(st.session_state.fetch_message)


# -------------------------------------------------
# FILTER SECTION
# -------------------------------------------------

st.sidebar.divider()

st.sidebar.subheader("Filters")

articles = st.session_state.articles

keyword_filter = st.sidebar.text_input(
    "Filter by keyword",
    placeholder="Enter a title or topic"
)

# Get available news sources
sources = sorted({
    get_source(article)
    for article in articles
    if get_source(article) != "Unknown Source"
})

selected_source = st.sidebar.selectbox(
    "News Source",
    ["All Sources"] + sources
)

# Date filter
apply_date_filter = st.sidebar.checkbox(
    "Filter by publication date"
)

selected_date = None

if apply_date_filter:
    selected_date = st.sidebar.date_input(
        "Select publication date",
        value=date.today()
    )


# Apply filters
filtered_articles = filter_articles(
    articles,
    keyword_filter,
    selected_source,
    selected_date
)


# -------------------------------------------------
# DASHBOARD METRICS
# -------------------------------------------------

total_articles = len(st.session_state.articles)

total_sources = len({
    get_source(article)
    for article in st.session_state.articles
    if get_source(article) != "Unknown Source"
})

filtered_count = len(filtered_articles)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Articles",
    total_articles
)

col2.metric(
    "News Sources",
    total_sources
)

col3.metric(
    "Filtered Articles",
    filtered_count
)


# -------------------------------------------------
# LATEST HEADLINES
# -------------------------------------------------

st.divider()

if st.session_state.last_keyword:

    st.subheader(
        f"Latest Headlines: {st.session_state.last_keyword}"
    )

else:

    st.subheader("Latest Headlines")


if not filtered_articles:

    st.info(
        "No articles available. Enter a search keyword "
        "in the sidebar and click Fetch Latest News."
    )

else:

    for article in filtered_articles:

        with st.container(border=True):

            # Article title
            st.subheader(
                article.get("title") or "Untitled Article"
            )

            # Source and date
            source_name = get_source(article)
            published_date = get_date(article)

            st.caption(
                f"📰 {source_name}  |  📅 "
                f"{published_date or 'Unknown Date'}"
            )

            # Description
            description = article.get("description")

            if description:
                st.write(description)

            # Article link
            article_url = article.get("url")

            if article_url:
                st.markdown(
                    f"[Read Full Article ↗]({article_url})"
                )


# -------------------------------------------------
# EXPORT NEWS
# -------------------------------------------------

st.divider()

st.subheader("📥 Export News")

if filtered_articles:

    dataframe = pd.DataFrame(filtered_articles)

    col1, col2 = st.columns(2)

    # CSV DOWNLOAD
    with col1:

        csv_data = dataframe.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download CSV",
            data=csv_data,
            file_name="news.csv",
            mime="text/csv",
            use_container_width=True
        )

    # EXCEL DOWNLOAD
    with col2:

        excel_buffer = BytesIO()

        dataframe.to_excel(
            excel_buffer,
            index=False,
            engine="openpyxl"
        )

        st.download_button(
            label="Download Excel",
            data=excel_buffer.getvalue(),
            file_name="news.xlsx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
            use_container_width=True
        )

else:

    st.caption(
        "Fetch news to enable CSV and Excel downloads."
    )


# -------------------------------------------------
# FOOTER
# -------------------------------------------------

st.divider()

st.caption(
    "NewsHub | Built with Python, Streamlit and NewsAPI"
)
