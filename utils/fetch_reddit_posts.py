import requests

# Function to retrieve new posts
NETFLIX_SUBREDDIT = "netflix"
TECHNOLOGY_SUBREDDIT = "technology"
GAMING_SUBREDDIT = "gaming"


def fetch_reddit_posts(subreddit=NETFLIX_SUBREDDIT):
    url = f"https://www.reddit.com/r/{subreddit}/new.json"
    headers = {"User-Agent": "kafka-stream-agent"}
    try:
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print("HTTP Error:", response.status_code)
            return []

        data = response.json()
        posts = data["data"]["children"]

        extracted = []
        for post in posts:
            p = post["data"]
            extracted.append(
                {
                    "id": p["id"],
                    "title": p["title"],
                    "author": p["author"],
                    "created_utc": p["created_utc"],
                    "score": p["score"],
                    "subreddit": p["subreddit"],
                    "selftext": p["selftext"],
                }
            )
        return extracted
    except Exception as e:
        print(f"There was an issue retrieving data from {subreddit} subreddit : {e}")
