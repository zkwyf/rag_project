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

    # 使用 MSET（最高效,但无法同时设置过期ttl）
    def batch_set_strings(self, data_dict):
        """
        批量设置String键值对
        :param data_dict: 字典 {key: value, key2: value2}
        :return: 操作结果
        """
        return self.client.mset(data_dict)

    def batch_set_strings_with_expire(self, data_dict, expire_seconds):
        """
        批量设置String键值对并设置过期时间
        :param data_dict: 字典 {key: value, key2: value2}
        :param expire_seconds: 过期时间（秒） None则永久
        :return: 操作结果 列表 [True,True,True...] 若false则失败
        """
        pipeline = self.client.pipeline()

        for key, value in data_dict.items():
            pipeline.set(key, value, ex=expire_seconds)

        return pipeline.execute()

    def batch_set_hashes_with_expire(self, hash_data, expire_seconds):
        """
        批量设置Hash数据
        :param hash_data: 字典 {hash_key: {field: value}, hash_key2: {field: value}}
        :param expire_seconds: 过期时间（秒） None则永久
        :return: 操作结果 列表 [True,True,True...] 若false则失败
        """
        pipeline = self.client.pipeline()
        for hash_key, field_dict in hash_data.items():
            pipeline.hset(hash_key, mapping=field_dict)
            if expire_seconds:
                pipeline.expire(hash_key, expire_seconds)
        return pipeline.execute()

    # 设置过期时间
    def expire(self, key, ex):
        """
        :param key: key名
        :param ex: 过期时间（秒）
        :return: True/False 成功或失败
        """
        return self.client.expire(key, ex)


if __name__ == "__main__":
    r = RedisClient()
    # 使用示例
    data = {"key1": "value1", "key2": "value2", "key3": "value3"}
    result = r.batch_set_strings_with_expire(data, 3600)  # 1小时后过期
    print( result)

    # 测试batch_set_hashes_with_expire
    hash_data = {
        "hash:key1": {"field1": "value1", "field2": "value2"},
        "hash:key2": {"field3": "value3", "field4": "value4"}
    }
    result = r.batch_set_hashes_with_expire(hash_data, 3600)
    print(result)