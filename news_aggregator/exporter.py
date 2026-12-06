
import pandas as pd
import os

EXPORT_FOLDER = "exports"

os.makedirs(EXPORT_FOLDER, exist_ok=True)


def export_csv(articles):

    if not articles:
        print("No news available to export!")
        return

    df = pd.DataFrame(articles)

    df.to_csv(
        os.path.join(EXPORT_FOLDER, "news.csv"),
        index=False
    )

    print("CSV exported successfully!")


def export_excel(articles):

    if not articles:
        print("No news available to export!")
        return

    df = pd.DataFrame(articles)

    df.to_excel(
        os.path.join(EXPORT_FOLDER, "news.xlsx"),
        index=False
    )

    print("Excel exported successfully!")
