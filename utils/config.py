import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key and model from environment variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")  # Default if not specified

# Other configuration constants
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 500