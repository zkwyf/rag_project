from redis import Redis
from base import config_gen as cfg

class RedisConn:
    def __init__(self):
        self.client = Redis(host=cfg.REDIS.HOST,
                           port=cfg.REDIS.PORT,
                           db=cfg.REDIS.DB,
                           password=cfg.REDIS.PASSWORD,
                           decode_responses= True)
        # 设置过期时间

    def expire(self, key, ex):
        """
        :param key: key名
        :param ex: 过期时间（秒）
        :return: True/False 成功或失败
        """
        return self.client.expire(key, ex)


if __name__ == "__main__":
    rc = RedisConn()
    print(rc.client.ping())




