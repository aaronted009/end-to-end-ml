import time
import json
from kafka import KafkaProducer
from fetch_reddit_posts import (
    fetch_reddit_posts,
    NETFLIX_SUBREDDIT,
    TECHNOLOGY_SUBREDDIT,
    GAMING_SUBREDDIT,
)


# Kafka producer
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

NETFLIX_TOPIC = "netflix_stream"
TECHNOLOGY_TOPIC = "technology_stream"
GAMING_TOPIC = "gaming_stream"

subreddits_topics = {
    NETFLIX_SUBREDDIT: NETFLIX_TOPIC,
    TECHNOLOGY_SUBREDDIT: TECHNOLOGY_TOPIC,
    GAMING_SUBREDDIT: GAMING_TOPIC,
}


def stream_to_kafka(interval=5):

    seen_ids = set()

    while True:
        for subreddit, topic in subreddits_topics.items():
            print(f"Streaming from /r/{subreddit} to Kafka…")
            posts = fetch_reddit_posts(subreddit)

            for post in posts:
                if post["id"] not in seen_ids:
                    print(f"→ New review in {subreddit} sent : {post['selftext'][:100]} ...")
                    try:
                        producer.send(
                            'reddit_posts', {
                                **post,
                                'topic': topic
                            }
                        )
                        seen_ids.add(post["id"])
                    except Exception as e:
                        print(
                            f"There was an issue sending review in {topic} topic : {e}"
                        )

            time.sleep(interval)

if __name__ == '__main__':
    stream_to_kafka()
