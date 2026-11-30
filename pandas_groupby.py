import pandas as pd
import sqlite3

# Connect to DB and read the AI data
conn = sqlite3.connect("library.db")
df = pd.read_sql("SELECT * FROM real_ai_analysis", conn)
conn.close()

# Merge with the books table to get the author name
df_books = pd.read_csv("books.csv")
df_full = pd.merge(df, df_books[["book_id", "author"]], on="book_id")

# PANDAS GROUPBY: Group by author, count books, and average the confidence
scorecard = df_full.groupby("author").agg(
    total_books=("book_id", "count"),
    avg_confidence=("ai_confidence", "mean")
).reset_index()

# Round the average confidence to 2 decimal places
scorecard["avg_confidence"] = scorecard["avg_confidence"].round(2)

print("--- AUTHOR SCORECARD (Pandas) ---")
print(scorecard)