from database import engine, Base

from stream_to_psql import save_post_to_db

# Simuler un post Reddit
fake_post = {
    "id": "test_123",
    "title": "Test post",
    "selftext": "This is a test post for Netflix",
    "subreddit": "netflix",
    "created_utc": 1700000000,  # Timestamp Unix
    "sentiment": "positive"  # Sera ajouté par le consumer d'analyse
}

print("🧪 Test d'insertion dans la DB...")
try:
    post = save_post_to_db(fake_post)
    print(f"Test réussi ! Post ID: {post.post_id}")
except Exception as e:
    print(f"Test échoué : {e}")
