import requests
import time
import json
import os
from datetime import datetime

url = "https://hacker-news.firebaseio.com/v0/topstories.json"

headers = {"User-Agent": "TrendPulse/1.0"}

categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

max_category = 25


def fetch(url):
    try:
        res = requests.get(url, headers=headers, timeout=5)
        res.raise_for_status()
        return res.json()
    except requests.RequestException as err:
        print(f"Request failed: {err}")
        return None


def getStoryId():
    data = fetch(url)
    return data


def detect_category(title):
    title = title.lower()
    scores = {}

    for cat, keywords in categories.items():
        scores[cat] = sum(1 for kw in keywords if kw in title)

    best_category = max(scores, key=scores.get)

    return best_category if scores[best_category] > 0 else None

def collect_data():
    story_ids = getStoryId()

    results = []
    counts = {}

    for cat in categories:
        counts[cat] = 0


    for sid in story_ids:

        all_full = True
        for cat in counts:
            if counts[cat] < max_category:
                all_full = False
                break

        if all_full:
            print("All categories filled")
            break

        story = fetch(f"https://hacker-news.firebaseio.com/v0/item/{sid}.json")

        if story is None:
            continue

        title = story.get("title")

        if title is None:
            continue

        category = detect_category(title)

        if category is None:
            continue

        if counts[category] >= max_category:
            continue

        data = {}
        data["post_id"] = story.get("id")
        data["title"] = title.strip()
        data["category"] = category
        data["score"] = story.get("score", 0)
        data["num_comments"] = story.get("descendants", 0)
        data["author"] = story.get("by", "unknown")
        data["collected_at"] = datetime.now().isoformat()

        results.append(data)

        counts[category] = counts[category] + 1

    return results, counts


def save_data(data):
    os.makedirs("data", exist_ok=True)
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    return filename


def generate_data():
    data, counts = collect_data()

    time.sleep(2)

    file_path = save_data(data)

    print("\nCategory distribution:")
    for k, v in counts.items():
        print(f"{k}: {v}")

    print(f"\nSaved {len(data)} records → {file_path}")


generate_data()