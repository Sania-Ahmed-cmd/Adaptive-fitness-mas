import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("USDA_API_KEY")

def search_food(food_name):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"

    params = {
        "api_key": API_KEY,
        "query": food_name,
        "pageSize": 3
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        return response.json()

    return {}