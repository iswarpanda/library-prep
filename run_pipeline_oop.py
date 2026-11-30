import pandas as pd
from database_manager import DatabaseManager
from ai_processor import AIProcessor
from logger_setup import get_logger
import time

log = get_logger("pipeline")

def main():
    start_total = time.perf_counter()
    log.info("Starting AI Pipeline...")
    
    db = DatabaseManager()
    ai = AIProcessor()
    db.create_tables()
    
    df_books = db.load_books_for_ai()
    results = []
    
    log.info(f"Processing {len(df_books)} books...")
    for index, row in df_books.iterrows():
        try:
            analysis = ai.analyze_book(row["description"])
            results.append({
                "book_id": int(row["book_id"]),
                "title": row["title"],
                "ai_genre": analysis.get("genre", "Unknown"),
                "ai_sentiment": analysis.get("sentiment", "Unknown"),
                "ai_confidence": float(analysis.get("confidence", 0.0))
            })
        except Exception as e:
            log.error(f"Failed to process book {row['book_id']}: {e}")
            
    df_results = pd.DataFrame(results)
    db.save_ai_results(df_results)
    
    log.info(f"Pipeline complete in {time.perf_counter() - start_total:.2f} seconds.")

if __name__ == "__main__":
    main()