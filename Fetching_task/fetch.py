import sqlite3
import requests

url = "https://openlibrary.org/search.json?q=electronics&limit=10"
response = requests.get(url, timeout=15)
books = response.json()["docs"]

link = sqlite3.connect("books.db")
link.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id     TEXT PRIMARY KEY,
        title  TEXT,
        author TEXT,
        year   INTEGER
    )
""")

for book in books:
    authors = ", ".join(book.get("author_name", ["Unknown"]))
    link.execute(
        "INSERT OR REPLACE INTO books VALUES (?, ?, ?, ?)",
        (book["key"], book.get("title"), authors, book.get("first_publish_year"))
    )
link.commit()

for title, author, year in link.execute("SELECT title, author, year FROM books"):
    print(title, "-", author, "-", year)

print("Books fetched:", len(books))

link.close()