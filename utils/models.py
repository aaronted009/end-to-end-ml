from sqlalchemy import Column, String, DateTime, Text, Integer
from datetime import datetime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class RedditPost(Base):
    __tablename__ = "reddit_posts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    post_id = Column(String(50), unique=True, nullable=False, index=True)
    title = Column(Text)
    text = Column(Text, nullable=False)
    sentiment = Column(String(20), nullable=False)
    
    subreddit = Column(String(100), nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.now)
    
    

