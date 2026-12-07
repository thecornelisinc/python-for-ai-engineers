# Settings: read from environment variables, or from the .env file.
import os

from dotenv import load_dotenv

load_dotenv()

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
TICKETS_API_URL = os.getenv("TICKETS_API_URL", "http://127.0.0.1:8000")
TICKETS_API_KEY = os.getenv("TICKETS_API_KEY")
