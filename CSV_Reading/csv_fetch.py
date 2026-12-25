import sqlite3
import csv
from pathlib import Path

folder = Path(__file__).parent

link = sqlite3.connect(folder / "data.db")


link.execute("""
    CREATE TABLE IF NOT EXISTS data (
        name  TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        age INTEGER 
    )
 """)

for row in csv.DictReader(open(folder / "data.csv", encoding="utf-8")):
    link.execute("INSERT OR IGNORE INTO data VALUES(?, ?, ?)",
                 (row["name"], row["email"],row["age"]))

link.commit()

for name,email,age in link.execute("SELECT name, email, age FROM data"):
     print(name, "-", email, "-", age)

link.close()