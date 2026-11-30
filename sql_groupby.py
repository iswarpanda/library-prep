import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# SQL GROUP BY: Doing the same math, but inside the database
query = """
    SELECT 
        b.author, 
        COUNT(a.book_id) as total_books,
        ROUND(AVG(a.ai_confidence), 2) as avg_confidence
    FROM real_ai_analysis a
    JOIN books b ON a.book_id = b.book_id
    GROUP BY b.author
    HAVING COUNT(a.book_id) >= 1
    ORDER BY total_books DESC
"""

cursor.execute(query)
results = cursor.fetchall()

print("--- AUTHOR SCORECARD (SQL) ---")
for row in results:
    print(f"Author: {row[0]} | Books: {row[1]} | Avg Confidence: {row[2]}")

conn.close()