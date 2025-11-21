import json
from kafka import KafkaConsumer
from sqlalchemy.exc import SQLAlchemyError
from database import SessionLocal
from models import RedditPost
import logging
from datetime import datetime


# consumer = KafkaConsumer(
#     "reddit_stream",
#     bootstrap_servers="localhost:9092",
#     auto_offset_reset="earliest",
#     enable_auto_commit=True,
#     value_deserializer=lambda m: json.loads(m.decode("utf-8"))
# )

KAFKA_BOOTSTRAP = "localhost:9092"
INPUT_TOPIC = "reddit_stream"
# GROUP_ID = "reddit_loader"

def create_consumer():
    return KafkaConsumer(
        INPUT_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP,
        # group_id=GROUP_ID,
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        value_deserializer=lambda x: json.loads(x.decode('utf-8'))
    )



def save_post_to_db(post_data):
    db = SessionLocal()
    try:
        
        created_at = post_data.get('created_utc')
        
        if created_at:
            
            # Si c'est un nombre, convertir
            if isinstance(created_at, (int, float)):
                created_at = datetime.fromtimestamp(created_at)
                
            # Si c'est déjà une string, formatter
            elif isinstance(created_at, str):
                try:
                    created_at = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                except:
                    created_at = datetime.now()
            else:
                created_at = datetime.now()
        else:
            created_at = datetime.now()
        
        post = RedditPost(
            post_id=post_data.get('id'),
            title=post_data.get('title'),
            text=post_data.get('selftext', ''),
            sentiment=post_data.get('sentiment', 'positif'),
            
            subreddit=post_data.get('subreddit'),
            
            created_at=created_at,

        )
        
        db.add(post)
        db.commit()
        print("Ajout du post dans PostgreSQL")
        db.refresh(post)
        
        return post
        
    except SQLAlchemyError as e:
        db.rollback()
        print("SQLAlchemy Error")
        raise
    finally:
        db.close()
        
def consume_and_load():
    consumer = create_consumer()
    
    try:
        for message in consumer:
            try:
                
                post_data = message.value
                print(post_data)
                save_post_to_db(post_data)
                
            except Exception as e:
                continue
                
    except KeyboardInterrupt:
        print("Arrêt de la fonction")
    finally:
        consumer.close()

if __name__ == "__main__":
    consume_and_load()



