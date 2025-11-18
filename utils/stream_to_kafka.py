import time
import json
from kafka import KafkaProducer
from fetch_reddit_posts import fetch_reddit_posts


# Kafka producer
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

TOPIC_NAME = "reddit_stream"

SUBREDDIT = "netflix"
def stream_to_kafka(subreddit=SUBREDDIT, interval=5):
    print(f"Streaming from /r/{subreddit} to Kafka…")

    seen_ids = set()

    while True:
        posts = fetch_reddit_posts(subreddit)

        for post in posts:
            if post["id"] not in seen_ids:
                print("→ New review sent :", post["selftext"])
                producer.send(TOPIC_NAME, post)
                seen_ids.add(post["id"])

        time.sleep(interval)


stream_to_kafka(SUBREDDIT)
