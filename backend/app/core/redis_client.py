"""
Redis client for caching and real-time data (optional - for production)
"""

import redis
from app.config import settings
import logging
from typing import Optional, Any
import json

logger = logging.getLogger(__name__)

class RedisClient:
    """Redis client wrapper for caching"""
    
    def __init__(self):
        self.client = None
        self.enabled = False
        self._connect()
    
    def _connect(self):
        """Connect to Redis if URL is provided"""
        if settings.REDIS_URL:
            try:
                self.client = redis.from_url(
                    settings.REDIS_URL,
                    decode_responses=True,
                    socket_connect_timeout=5
                )
                self.enabled = True
                logger.info("Redis connected successfully")
            except Exception as e:
                logger.warning(f"Redis connection failed: {e}. Caching disabled.")
        else:
            logger.info("Redis not configured. Caching disabled.")
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        if not self.enabled:
            return None
        try:
            value = self.client.get(key)
            return json.loads(value) if value else None
        except Exception as e:
            logger.error(f"Redis get error: {e}")
            return None
    
    def set(self, key: str, value: Any, expire_seconds: int = 300):
        """Set value in cache"""
        if not self.enabled:
            return
        try:
            self.client.setex(key, expire_seconds, json.dumps(value))
        except Exception as e:
            logger.error(f"Redis set error: {e}")
    
    def delete(self, key: str):
        """Delete from cache"""
        if not self.enabled:
            return
        try:
            self.client.delete(key)
        except Exception as e:
            logger.error(f"Redis delete error: {e}")
    
    def clear_prefix(self, prefix: str):
        """Clear all keys with given prefix"""
        if not self.enabled:
            return
        try:
            keys = self.client.keys(f"{prefix}*")
            if keys:
                self.client.delete(*keys)
        except Exception as e:
            logger.error(f"Redis clear error: {e}")

# Global Redis instance
redis_client = RedisClient()