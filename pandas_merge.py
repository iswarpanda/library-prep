import pandas as pd

# 1. Load the CSVs into Pandas DataFrames
df_books = pd.read_csv("books.csv")
df_loans = pd.read_csv("loans.csv")

print("--- BOOKS TABLE ---")
print(df_books.head(3)) 

# 2. Merge the tables on the 'book_id' column
df_merged = pd.merge(df_loans, df_books, on="book_id", how="inner")

print("\n--- MERGED DATA ---")
print(df_merged[["member_name", "days_late", "title"]])

# 3. Filter for overdue books (more than 14 days late)
overdue_books = df_merged[df_merged["days_late"] > 14]
print("\n--- OVERDUE BOOKS ---")
print(overdue_books[["member_name", "days_late", "title"]])