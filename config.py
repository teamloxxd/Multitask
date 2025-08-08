import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_ID = int(os.getenv("API_ID", 0))
    API_HASH = os.getenv("API_HASH", "")
    BOT_TOKEN = os.getenv("BOT_TOKEN", "")
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
    MONGO_URI = os.getenv("MONGO_URI", "")
