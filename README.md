# 📰 NewsHub – News Aggregator

NewsHub is a Python-based News Aggregator that allows users to fetch, search, filter, store, and export news articles based on their interests.

The project provides two interfaces:

- **Command-Line Interface (CLI):** Run the application through the terminal.
- **Web Application:** An interactive website developed using Streamlit.

Users can search for topics such as Technology, Artificial Intelligence, Sports, Business, and Food and view relevant news articles.

## ✨ Features

- **News Fetching:** Fetch news articles using NewsAPI.
- **Keyword Search:** Search news using different topics and keywords.
- **Source Filtering:** Filter articles by news source.
- **Date Filtering:** Filter articles by publication date.
- **Duplicate Removal:** Remove duplicate articles using their URLs.
- **Data Storage:** Store articles in JSON and SQLite databases.
- **CSV Export:** Download news articles in CSV format.
- **Excel Export:** Export news articles into Excel spreadsheets.
- **Web Interface:** Interactive website built using Streamlit.
- **CLI Support:** Access news aggregation features through the terminal.
- **Custom UI:** Elegant Burgundy color theme for the website.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| NewsAPI | Fetching news articles |
| Pandas | Data processing |
| SQLite | Database management |
| JSON | Data storage |
| Requests | API requests |
| OpenPyXL | Excel file generation |
| Python-dotenv | Environment variable management |
| CSS | Website styling |

## 📂 Project Structure

```text
News-Aggregator/
│
├── news_aggregator/
│   ├── __init__.py
│   ├── fetcher.py
│   ├── filters.py
│   ├── deduplicator.py
│   ├── storage.py
│   └── exporter.py
│
├── data/
├── exports/
│
├── app.py
├── main.py
├── style.css
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

**Note:** The `.env` file is stored locally and is not uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd News-Aggregator
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 🔑 API Configuration

NewsHub uses NewsAPI to fetch news articles.

Follow these steps to configure your API key:

1. Visit [NewsAPI](https://newsapi.org/).
2. Create an account.
3. Generate your own API key.
4. Create a `.env` file in the main project folder.
5. Add the following line:

```env
NEWS_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own NewsAPI key.

**Important Security Note:**

- Never upload your `.env` file to GitHub.
- Never share your personal API key publicly.
- The `.env` file is excluded from Git using `.gitignore`.
- Every user must configure their own API key.

## ▶️ Running the Project

### Run the Web Application

Start the Streamlit website using:

```bash
python -m streamlit run app.py
```

The website will open in your browser at:

```text
http://localhost:8501
```

### Run the CLI Application

Run the command-line version using:

```bash
python main.py
```

## 🌐 Web Application Highlights

The NewsHub website provides:

- Search news using keywords.
- Display latest news headlines.
- Filter articles by keyword, source, and date.
- View total articles and available news sources.
- Read complete articles through external links.
- Download news data in CSV and Excel formats.
- Elegant Burgundy-themed user interface.

## 📊 Data Export

NewsHub supports two export formats:

**1. CSV Export**
- Download news articles in CSV format.
- Useful for spreadsheet applications and data analysis.

**2. Excel Export**
- Download news articles in `.xlsx` format.
- Useful for organizing and reviewing news data.

## 🎯 Learning Outcomes

This project demonstrates:

- Python programming and modular programming.
- REST API integration.
- Data processing using Pandas.
- File handling using JSON.
- Database operations using SQLite.
- CSV and Excel file generation.
- Web application development using Streamlit.
- CSS-based website customization.
- Git and GitHub version control.

## 🔮 Future Enhancements

- Integrate additional news sources and RSS feeds.
- Add category-based news browsing.
- Display trending news and popular topics.
- Implement sentiment analysis of news articles.
- Add user authentication and personalized news preferences.
- Deploy the application online.
- Improve responsive design and user experience.

## 👩‍💻 Author

**Zalak Patel**

AI & Data Science Student

GitHub: [zalak1966](https://github.com/zalak1966)

---

⭐ If you find this project useful, consider giving the repository a star!