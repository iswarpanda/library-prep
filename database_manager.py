import sqlite3
import pandas as pd

class DatabaseManager:
    """A class to manage all SQLite database operations."""
    
    def __init__(self, db_name="library.db"):
        self.db_name = db_name

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    book_id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT,
                    year INTEGER,
                    description TEXT
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS real_ai_analysis (
                    book_id INTEGER PRIMARY KEY,
                    title TEXT,
                    ai_genre TEXT,
                    ai_sentiment TEXT,
                    ai_confidence REAL
                )
            """)
            conn.commit()
            print("✅ Tables created successfully.")

    def save_ai_results(self, df_results):
        with self.get_connection() as conn:
            df_results.to_sql("real_ai_analysis", conn, if_exists="replace", index=False)
            print("✅ AI results saved to database.")

    def load_books_for_ai(self):
        """Reads books from the CSV to ensure we have the description column."""
        df = pd.read_csv("books.csv")
        return df

    def get_author_scorecard(self):
        query = """
            SELECT 
                b.author, 
                COUNT(a.book_id) as total_books,
                ROUND(AVG(a.ai_confidence), 2) as avg_confidence
            FROM real_ai_analysis a
            JOIN books b ON a.book_id = b.book_id
            GROUP BY b.author
            ORDER BY total_books DESC
        """
        with self.get_connection() as conn:
            return pd.read_sql(query, conn)

    def create_users_table(self):
        """Creates a users table for login."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )
            """)
            try:
                cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("admin", "library123"))
                conn.commit()
                print("✅ Default admin user created.")
            except sqlite3.IntegrityError:
                pass

    def verify_login(self, username, password):
        """Checks if the username and password match the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
            user = cursor.fetchone()
            return user is not None

    def create_sync_logs_table(self):
        """Creates a table to track API sync attempts."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sync_logs (
                    sync_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    status TEXT NOT NULL,
                    message TEXT,
                    sync_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def log_sync_result(self, status, message):
        """Saves the result of an API call."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO sync_logs (status, message) VALUES (?, ?)",
                (status, message)
            )
            conn.commit()