
import json
import sqlite3
import os

DATA_FOLDER = "data"

os.makedirs(DATA_FOLDER, exist_ok=True)


def save_json(articles):

    path = os.path.join(DATA_FOLDER, "news.json")

    with open(path, "w", encoding="utf-8") as file:
        json.dump(articles, file, indent=4)

    print("News saved to JSON!")


def load_json():

    path = os.path.join(DATA_FOLDER, "news.json")

    if not os.path.exists(path):
        return []

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_database(articles):

    connection = sqlite3.connect(
        os.path.join(DATA_FOLDER, "news.db")
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            source TEXT,
            author TEXT,
            description TEXT,
            url TEXT UNIQUE,
            publishedAt TEXT
        )
    """)

    for article in articles:

        cursor.execute("""
            INSERT OR IGNORE INTO news
            (title, source, author, description, url, publishedAt)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            article.get("title"),
            article.get("source"),
            article.get("author"),
            article.get("description"),
            article.get("url"),
            article.get("publishedAt")
        ))

    connection.commit()
    connection.close()

    print("News saved to SQLite!")
