
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")


def fetch_news(keyword="technology"):

    if not API_KEY:
        print("ERROR: API key not found in .env file!")
        return []

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": keyword,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 20,
        "apiKey": API_KEY
    }

    try:
        print("\nConnecting to NewsAPI...")

        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        print("Status Code:", response.status_code)

        data = response.json()

        if response.status_code != 200:
            print("API Error:", data.get("message"))
            return []

        articles = []

        for item in data.get("articles", []):

            if not item.get("title") or not item.get("url"):
                continue

            article = {
                "title": item.get("title"),
                "source": item.get("source", {}).get("name"),
                "author": item.get("author"),
                "description": item.get("description"),
                "url": item.get("url"),
                "publishedAt": item.get("publishedAt")
            }

            articles.append(article)

        print("Articles received:", len(articles))

        return articles

    except requests.RequestException as error:
        print("Connection Error:", error)
        return []
