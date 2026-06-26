from dotenv import load_dotenv
import os

load_dotenv()

DATABASE = "sqlite:///data/jobs.db"

HEADLESS = False

TIMEOUT = 30000

LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")