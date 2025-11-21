from database import engine, Base

from stream_to_psql import save_post_to_db

# Simuler un post Reddit
fake_post = {
    "id": "test_1",
    "title": "Test post",
    "selftext": "This is a test post for Netflix",
    "subreddit": "netflix",
    "created_utc": 1700000000, 
    "sentiment": "positive"  
}

print("Test d'insertion dans la DB...")
try:
    post = save_post_to_db(fake_post)
    print(f"Test réussi ! Post ID: {post.post_id}")
except Exception as e:
    print(f"Test échoué : {e}")
