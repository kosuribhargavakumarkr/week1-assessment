import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

if api_key:
    print("API_KEY loaded successfully")
else:
    print("API_KEY not found")