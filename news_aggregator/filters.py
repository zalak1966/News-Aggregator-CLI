
def filter_by_keyword(articles, keyword):

    return [
        article for article in articles
        if keyword.lower() in (
            (article.get("title") or "") + " " +
            (article.get("description") or "")
        ).lower()
    ]


def filter_by_source(articles, source):

    return [
        article for article in articles
        if source.lower() in (
            article.get("source") or ""
        ).lower()
    ]


def filter_by_date(articles, date):

    return [
        article for article in articles
        if (article.get("publishedAt") or "").startswith(date)
    ]
