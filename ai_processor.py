import os
import json
import random
from dotenv import load_dotenv
from openai import OpenAI

class AIProcessor:
    """A class to manage AI analysis with strict guardrails."""
    
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.use_real_ai = self.api_key and not self.api_key.startswith("sk-fake")
        
        if self.use_real_ai:
            self.client = OpenAI(api_key=self.api_key)
            print("🤖 Real AI Engine Activated.")
        else:
            print("⚠️ Mock AI Engine Activated (No real key found).")

    def validate_ai_output(self, data: dict) -> dict:
        """
        GUARDRAIL: Ensures the AI output matches our exact requirements.
        If it fails, we return safe default values instead of crashing the app.
        """
        try:
            genre = str(data["genre"]).strip()
            sentiment = str(data["sentiment"]).lower().strip()
            confidence = float(data["confidence"])

            # Enforce SQL constraints (Confidence must be between 0.0 and 1.0)
            if confidence < 0.0:
                confidence = 0.0
            elif confidence > 1.0:
                confidence = 1.0

            # Enforce specific sentiment values
            if sentiment not in ["positive", "neutral", "mixed", "negative"]:
                sentiment = "neutral"

            return {
                "genre": genre,
                "sentiment": sentiment,
                "confidence": confidence
            }
        except (KeyError, ValueError, TypeError) as e:
            print(f"🚨 Guardrail triggered: Bad AI output format. Error: {e}")
            # Fallback safe data
            return {"genre": "Unknown", "sentiment": "neutral", "confidence": 0.0}

    def analyze_book(self, description: str) -> dict:
        if not self.use_real_ai:
            return {
                "genre": random.choice(["Fiction", "Classic", "Dystopian"]), 
                "sentiment": "neutral", 
                "confidence": 0.80
            }
        
        try:
            # PROMPT ENGINEERING: Strict system prompt
            system_prompt = """
            You are a library data extraction bot. 
            Analyze the book description.
            Return ONLY a valid JSON object with EXACTLY these keys:
            - "genre" (string)
            - "sentiment" (string, must be one of: positive, neutral, mixed, negative)
            - "confidence" (float between 0.0 and 1.0)
            Do not include any other text, markdown formatting, or explanations.
            """

            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": description}
                ],
                response_format={"type": "json_object"}, # Force JSON
                temperature=0.0 # 0.0 = Focus on accuracy, not creativity
            )
            
            raw_json = json.loads(response.choices[0].message.content)
            
            # Pass the raw JSON through our Guardrail
            return self.validate_ai_output(raw_json)
            
        except Exception as e:
            print(f"🚨 AI API Error: {e}")
            return {"genre": "Unknown", "sentiment": "neutral", "confidence": 0.0}