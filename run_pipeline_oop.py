import pandas as pd
from database_manager import DatabaseManager
from ai_processor import AIProcessor

def main():
    # 1. Instantiate the objects
    db = DatabaseManager()
    ai = AIProcessor()
    
    # 2. Setup Database
    db.create_tables()
    
    # 3. Get Data (Now safely reads from CSV)
    df_books = db.load_books_for_ai()
    
    # 4. Process with AI
    results = []
    print(f"Processing {len(df_books)} books...")
    for index, row in df_books.iterrows():
        # Now 'description' will definitely exist
        analysis = ai.analyze_book(row["description"])
        
        results.append({
            "book_id": int(row["book_id"]),
            "title": row["title"],
            "ai_genre": analysis.get("genre", "Unknown"),
            "ai_sentiment": analysis.get("sentiment", "Unknown"),
            "ai_confidence": float(analysis.get("confidence", 0.0))
        })
        
    df_results = pd.DataFrame(results)
    
    # 5. Save Results
    db.save_ai_results(df_results)
    
    # 6. Verify Scorecard
    print("\n--- AUTHOR SCORECARD ---")
    print(db.get_author_scorecard())

if __name__ == "__main__":
    main()