import redis
import json
import time

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0
CACHE_TTL = 3600

class RedisCache:
    def __init__(self):
        self.client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB)
    
    def set(self, key, value, ttl=CACHE_TTL):
        serialized = json.dumps(value)
        self.client.setex(key, ttl, serialized)
    
    def get(self, key):
        data = self.client.get(key)
        if data:
            return json.loads(data)
        return None
    
    def delete(self, key):
        return self.client.delete(key)
    
    def increment(self, key):
        return self.client.incr(key)
    
    def get_tasks_cache(self, user_id):
        return self.get(f"tasks:{user_id}")
    
    def set_tasks_cache(self, user_id, tasks, ttl=300):
        self.set(f"tasks:{user_id}", tasks, ttl)
