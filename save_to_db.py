import csv
import sqlite3
from ai_mock import mock_ai_analyze

# 1. Connect to SQLite (this creates the file if it doesn't exist)
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# 2. Create the table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS book_analysis (
        book_id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        ai_genre TEXT,
        ai_sentiment TEXT,
        ai_confidence REAL
    )
""")

# 3. Read the CSV and process each book
with open("books.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        # Get the fake AI analysis
        analysis = mock_ai_analyze(row["description"])
        
        # 4. Insert into SQL (Notice we cast book_id to int!)
        cursor.execute("""
            INSERT OR REPLACE INTO book_analysis 
            (book_id, title, ai_genre, ai_sentiment, ai_confidence)
            VALUES (?, ?, ?, ?, ?)
        """, (
            int(row["book_id"]), 
            row["title"], 
            analysis["genre"], 
            analysis["sentiment"], 
            analysis["confidence"]
        ))

conn.commit()
print("Data successfully saved to library.db!")

# 5. Verify the data is in there
cursor.execute("SELECT * FROM book_analysis")
rows = cursor.fetchall()

print("\n--- DATABASE CONTENTS ---")
for row in rows:
    print(row)

conn.close()