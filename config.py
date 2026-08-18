import os

from dotenv import load_dotenv


load_dotenv()

API_KEY = os.environ["ANTHROPIC_API_KEY"]

print("API key loaded:", bool(API_KEY))
