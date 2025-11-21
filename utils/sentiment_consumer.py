from kafka import KafkaConsumer, KafkaProducer
import json, joblib
import numpy as np
from modeling import predict_tweet_label
from stream_to_kafka import subreddits_topics

consumer = KafkaConsumer(
    subreddits_topics,
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

while True:
    for topic in subreddits_topics.values():
        print(f"Listening {topic} from Kafka…")

        for msg in consumer:
            reddit_data = msg.value

            sentiment = predict_tweet_label(reddit_data["selftext"])

            payload = {
                **reddit_data,
                "sentiment": sentiment
            }

            producer.send("reddit_sentiment", payload)
            producer.flush()
            print("Processed:", payload["id"])