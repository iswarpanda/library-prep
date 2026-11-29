import random

def mock_ai_analyze(description: str) -> dict:
    """Simulates an AI returning genre + sentiment for a book description."""
    genres = ["Fiction", "Science Fiction", "Romance", "Dystopian", "Classic"]
    sentiments = ["positive", "neutral", "mixed"]

    return {
        "genre": random.choice(genres),
        "sentiment": random.choice(sentiments),
        "confidence": round(random.uniform(0.70, 0.99), 2)
    }

# Test it
if __name__ == "__main__":
    test_desc = "A mysterious millionaire throws lavish parties."
    print(mock_ai_analyze(test_desc))