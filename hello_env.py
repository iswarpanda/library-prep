import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
db_path = os.getenv("DB_PATH", "library.db")

if not api_key:
    raise EnvironmentError("OPENAI_API_KEY missing from .env")

print(f"API key loaded: {api_key[:6]}...{api_key[-4:]}")
print(f"Database will be created at: {db_path}")