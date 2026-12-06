
def remove_duplicates(articles):

    unique_articles = []
    seen_urls = set()

    for article in articles:

        url = article.get("url")

        if url and url not in seen_urls:
            seen_urls.add(url)
            unique_articles.append(article)

    return unique_articles
