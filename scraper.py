import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime

DB = "news.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE,
            url TEXT,
            scraped_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def scrape():
    res = requests.get("https://news.ycombinator.com/", timeout=10)
    soup = BeautifulSoup(res.text, "html.parser")
    items = soup.select(".titleline > a")

    conn = sqlite3.connect(DB)
    new_count = 0
    for item in items:
        title = item.get_text()
        url = item.get("href", "")
        try:
            conn.execute(
                "INSERT INTO articles (title, url, scraped_at) VALUES (?, ?, ?)",
                (title, url, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )
            new_count += 1
        except sqlite3.IntegrityError:
            pass  # skip duplicates
    conn.commit()
    conn.close()
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Scraped {new_count} new articles.")

if __name__ == "__main__":
    init_db()
    scrape()
