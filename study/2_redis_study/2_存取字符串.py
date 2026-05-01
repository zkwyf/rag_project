# 导入 Redis 客户端
import redis
from base import config_gen as cfg

class RedisClient:
    def __init__(self):
        self.client = redis.Redis(
            host=cfg.REDIS.HOST,
            port=cfg.REDIS.PORT,
            password=cfg.REDIS.PASSWORD,
            db=1,  # 1号数据库用于测试
            decode_responses=True # 设置返回结果为字符串
        )

    def set(self, key, value, ex=30):
        """
        设置键值对
        :param key: 键
        :param value: 值
        :param ex: 过期时间（秒）
        :return: None
        """
        self.client.set(key, value, ex=ex)  # 设置键值对

    def get(self, key):
        """
        获取键对应的值
        :param key: 键
        :return: 值
        """
        return self.client.get(key)


if __name__ == "__main__":
    # 创建 Redis 客户端
    R = RedisClient()

    # 设置和获取字符串
    key = "my_string"
    value = "Hello, Redids"
    R.set(key, value)
    print(R.get(key))