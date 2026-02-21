import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("RAWG_API_KEY")

def search_game(name: str) -> dict | None:
    url = "https://api.rawg.io/api/games"
    params = {
        "key": API_KEY,
        "search": name,
        "page_size": 1
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        if not data["results"]:
            return None
        return data["results"][0]

    except requests.exceptions.HTTPError:
        print("API Error!")
        return None
    except requests.exceptions.ConnectionError:
        print("Connection Error")
        return None