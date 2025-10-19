
import requests
import os
from typing import List, Dict

NEWSAPI_URL = "https://newsapi.org/v2/everything"

def fetch_news(query: str, api_key: str, page_size: int = 20) -> List[Dict]:
    params = {
        "q": query,
        "pageSize": page_size,
        "language": "en",
        "sortBy": "publishedAt",
        "apiKey": api_key,
    }
    r = requests.get(NEWSAPI_URL, params=params, timeout=10)
    r.raise_for_status()
    data = r.json().get("articles", [])
    return [
        {
            "publishedAt": a["publishedAt"],
            "title": a["title"],
            "description": a.get("description"),
            "url": a.get("url"),
            "source": a.get("source", {}).get("name"),
        }
        for a in data
    ]

if __name__ == "__main__":
    key = os.getenv("NEWS_API_KEY", None)
    if not key:
        print("Set NEWS_API_KEY environment variable for a quick demo")
    else:
        arts = fetch_news("Apple", key, page_size=5)
        for a in arts:
            print(a["publishedAt"], a["title"])

