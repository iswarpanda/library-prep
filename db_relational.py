import sqlite3
import pandas as pd

# 1. Connect to SQLite
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# 2. Create the Books table (PRIMARY KEY)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT,
        year INTEGER
    )
""")

# 3. Create the Loans table (FOREIGN KEY pointing to books)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS loans (
        loan_id INTEGER PRIMARY KEY,
        book_id INTEGER,
        member_name TEXT,
        days_late INTEGER,
        FOREIGN KEY (book_id) REFERENCES books(book_id)
    )
""")

# 4. Use Pandas to magically insert the CSV data into SQL!
df_books = pd.read_csv("books.csv")
# We use if_exists="replace" so it overwrites the old table if you run it twice
df_books[["book_id", "title", "author", "year"]].to_sql("books", conn, if_exists="replace", index=False)

df_loans = pd.read_csv("loans.csv")
df_loans.to_sql("loans", conn, if_exists="replace", index=False)

print("Relational database successfully created with Primary and Foreign keys!")
conn.close()