import os
from dotenv import load_dotenv

load_dotenv() #Reads the .env file and makes its values available as environment variables.

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")
