import redis
from config import REDIS_HOST, REDIS_PORT, REDIS_USERNAME, REDIS_PASSWORD

try:
    # Replace with your actual Redis host, port, and password
   cache = redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        username=REDIS_USERNAME,
        password=REDIS_PASSWORD,
        decode_responses=True,
    )

    # Test connection
   cache.ping()
   print("Successfully connected to Redis!")

    # Example: Set and get a value
   cache.set('foo', 'bar')
   print("Value retrieved from Redis:", cache.get('foo'))

except Exception as e:
    print(f"Failed to connect to Redis: {e}")


def cache_book(book_id, book_data):
    cache.set(f"book:{book_id}", book_data)

def get_cached_book(book_id):
   book_data = cache.get(f"book:{book_id}")
   return book_data if book_data else None

def cache_user_preferences(user_id, preferences):
    cache.set(f"user:{user_id}:preferences", preferences)

def get_cached_preferences(user_id):
    return cache.get(f"user:{user_id}:preferences")

