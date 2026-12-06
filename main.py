
from news_aggregator.fetcher import fetch_news
from news_aggregator.filters import (
    filter_by_keyword,
    filter_by_source,
    filter_by_date
)
from news_aggregator.deduplicator import remove_duplicates
from news_aggregator.storage import (
    save_json,
    load_json,
    save_database
)
from news_aggregator.exporter import (
    export_csv,
    export_excel
)


def display_news(articles):

    if not articles:
        print("\nNo articles found!")
        return

    for index, article in enumerate(articles, 1):
        print("\n", "=" * 60)
        print(f"{index}. {article.get('title')}")
        print("Source:", article.get("source"))
        print("Published:", article.get("publishedAt"))
        print("URL:", article.get("url"))


def main():

    articles = load_json()

    while True:

        print("\n====== NEWS AGGREGATOR CLI ======")
        print("1. Fetch Latest News")
        print("2. Display All News")
        print("3. Search by Keyword")
        print("4. Filter by Source")
        print("5. Filter by Date")
        print("6. Save News")
        print("7. Export to CSV")
        print("8. Export to Excel")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            keyword = input("Enter news keyword: ")

            new_articles = fetch_news(keyword)

            articles = remove_duplicates(
                articles + new_articles
            )

            print(len(new_articles), "articles fetched.")
            print(len(articles), "unique articles available.")

            display_news(new_articles)

        elif choice == "2":

            display_news(articles)

        elif choice == "3":

            keyword = input("Enter keyword: ")

            result = filter_by_keyword(
                articles, keyword
            )

            display_news(result)

        elif choice == "4":

            source = input("Enter source name: ")

            result = filter_by_source(
                articles, source
            )

            display_news(result)

        elif choice == "5":

            date = input("Enter date (YYYY-MM-DD): ")

            result = filter_by_date(
                articles, date
            )

            display_news(result)

        elif choice == "6":

            save_json(articles)
            save_database(articles)

        elif choice == "7":

            export_csv(articles)

        elif choice == "8":

            export_excel(articles)

        elif choice == "9":

            print("Thank you for using News Aggregator!")
            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
