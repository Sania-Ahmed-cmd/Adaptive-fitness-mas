import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("EXERCISE_API_KEY")

headers = {
    "X-RapidAPI-Key": API_KEY,
    "X-RapidAPI-Host": "exercisedb.p.rapidapi.com"
}

BASE_URL = "https://exercisedb.p.rapidapi.com"

def fetch_exercises(body_part="chest"):
    url = f"{BASE_URL}/exercises/bodyPart/{body_part}"

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()[:5]

    return []