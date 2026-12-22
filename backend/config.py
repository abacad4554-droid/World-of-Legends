import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./world_of_legends.db").strip()
ALLOWED_ORIGINS = [
    x.strip() for x in os.getenv("ALLOWED_ORIGINS", "http://localhost:5500").split(",")
    if x.strip()
]
INITDATA_MAX_AGE = int(os.getenv("INITDATA_MAX_AGE", "86400"))
