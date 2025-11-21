from kafka import KafkaConsumer, KafkaProducer
import json
from modeling import predict_post_label
from stream_to_kafka import subreddits_topics
import threading
import os


producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def process_posts_prediction(topic_name: str):
    
    print(f"Listening {topic_name} from Kafka…")
    
    consumer = KafkaConsumer(
        topic_name,
        bootstrap_servers="localhost:9092",
        value_deserializer=lambda v: json.loads(v.decode("utf-8"))
    )
        
    for msg in consumer:
        
        reddit_data = msg.value
        
        sentiment = predict_post_label(reddit_data["selftext"])
        if not sentiment: continue

        payload = {
            **reddit_data,
            "sentiment": sentiment
        }

        producer.send("reddit_sentiment", payload)
        producer.flush()
        print("Processed:", payload["selftext"][:50], '..')
        print("Sentiment:", sentiment)
        
        
if __name__ == '__main__':   
         
    for topic in subreddits_topics.values():
        
        thread = threading.Thread(target=process_posts_prediction, args=(topic,))
        thread.start()