import time
from django_redis import get_redis_connection

class RedisLock:
    def __init__(self, key, timeout=5):
        self.key = f"lock:{key}"
        self.timeout = timeout
        self.redis = get_redis_connection("default")

    def acquire(self):
        # SETNX = set if not exist
        return self.redis.set(self.key, 1, nx=True, ex=self.timeout)

    def release(self):
        self.redis.delete(self.key)
