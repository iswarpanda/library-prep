import os
import json
import sqlite3
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

# ==========================================
# 1. EXTRACT & SETUP
# ==========================================
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Safety Net: Check if you are using the real key or the fake one
use_real_ai = api_key and not api_key.startswith("sk-fake")

if use_real_ai:
    client = OpenAI(api_key=api_key)
    print("🤖 REAL AI ENGINE ACTIVATED.")
else:
    print("⚠️ Using MOCK AI (Please add a real OpenAI key to .env to use the real engine).")

# ==========================================
# 2. TRANSFORM & ENHANCE (The AI Engine)
# ==========================================
def analyze_with_ai(description: str) -> dict:
    """Sends the text to OpenAI or uses a Mock AI if no key is found."""
    if not use_real_ai:
        # Mock fallback so the code still runs without an API key
        import random
        return {
            "genre": random.choice(["Fiction", "Classic", "Dystopian"]), 
            "sentiment": "neutral", 
            "confidence": 0.80
        }
    
    try:
        # REAL AI CALL
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a librarian. Analyze the book description and return ONLY a JSON object with keys: 'genre', 'sentiment', 'confidence'. Confidence must be a float between 0.0 and 1.0."
                },
                {"role": "user", "content": description}
            ],
            response_format={"type": "json_object"} # Forces AI to return valid JSON
        )
        
        # Parse the JSON string the AI returned into a Python dictionary
        result = json.loads(response.choices[0].message.content)
        return result
        
    except Exception as e:
        print(f"🚨 AI Error: {e}. Falling back to default values.")
        return {"genre": "Unknown", "sentiment": "Unknown", "confidence": 0.0}

# ==========================================
# 3. LOAD (Run the Pipeline)
# ==========================================
def run_pipeline():
    # Step A: Read CSV
    df_books = pd.read_csv("books.csv")
    results = []
    
    # Step B: Loop through and analyze each book
    print("Processing books...")
    for index, row in df_books.iterrows():
        analysis = analyze_with_ai(row["description"])
        
        # Prepare the data for SQL
        results.append({
            "book_id": int(row["book_id"]),
            "title": row["title"],
            "ai_genre": analysis.get("genre", "Unknown"),
            "ai_sentiment": analysis.get("sentiment", "Unknown"),
            "ai_confidence": float(analysis.get("confidence", 0.0))
        })
    
    df_results = pd.DataFrame(results)

    # Step C: Save to Database
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    
    # Drop the old table if it exists so we don't get duplicates
    cursor.execute("DROP TABLE IF EXISTS real_ai_analysis") 
    conn.commit()
    
    # Use pandas to_sql for easy insertion
    df_results.to_sql("real_ai_analysis", conn, if_exists="replace", index=False)
    
    print("\n✅ Pipeline Complete! Data saved to 'real_ai_analysis' table.")
    print("\n--- DATABASE PREVIEW ---")
    print(df_results)
    conn.close()

# --- EXECUTE SKELETON ---
if __name__ == "__main__":
    run_pipeline()