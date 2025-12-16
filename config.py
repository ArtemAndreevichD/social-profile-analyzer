from dotenv import load_dotenv
from openai import OpenAI
from apify_client import ApifyClient
import os

load_dotenv()

APIFY_TOKEN = os.getenv("APIFY_TOKEN")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")

if not APIFY_TOKEN:
    raise RuntimeError("APIFY_TOKEN is missing in .env")
if not DEEPSEEK_API_KEY:
    raise RuntimeError("DEEPSEEK_API_KEY is missing in .env")

def get_apify_client():
    return ApifyClient(APIFY_TOKEN)

def get_deepseek_client():
    return OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)