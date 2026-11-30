import os
import json
import random
from dotenv import load_dotenv
from openai import OpenAI

class AIProcessor:
    """A class to manage AI (Real or Mock) analysis."""
    
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.use_real_ai = self.api_key and not self.api_key.startswith("sk-fake")
        
        if self.use_real_ai:
            self.client = OpenAI(api_key=self.api_key)
            print("🤖 Real AI Engine Activated.")
        else:
            print("⚠️ Mock AI Engine Activated (No real key found).")

    def analyze_book(self, description: str) -> dict:
        if not self.use_real_ai:
            return {
                "genre": random.choice(["Fiction", "Classic", "Dystopian"]), 
                "sentiment": "neutral", 
                "confidence": 0.80
            }
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Analyze the book description and return ONLY a JSON object with keys: 'genre', 'sentiment', 'confidence'."},
                    {"role": "user", "content": description}
                ],
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"🚨 AI Error: {e}")
            return {"genre": "Unknown", "sentiment": "Unknown", "confidence": 0.0}