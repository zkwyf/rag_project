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

    # 获取所有键(低效)
    def _get_keys_by_pattern_low(self,pattern):
        return self.client.keys(pattern= pattern)

    # 批量获取键(高效,推荐用于生产)
    def _get_keys_by_pattern(self,pattern):
        keys = []
        cursor = 0
        while True:
            cursor, partial_keys = self.client.scan(cursor=cursor, match=pattern, count=100)
            keys.extend(partial_keys)
            if cursor == 0:  # 迭代结束
                break
        return keys

    # 使用 MGET（最高效，但仅适用于String）
    def _batch_get_strings(self,keys,return_list= False):
        values = self.client.mget(keys)  # 一次性获取所有String值
        if return_list:
            return values
        else:
            return dict(zip(keys, values))

    # 批量获取多个Hash的所有字段
    def _batch_get_hashes(self,hash_keys,return_list= False):
        pipeline = self.client.pipeline()
        for key in hash_keys:
            pipeline.hgetall(key)  # 获取整个Hash
        results = pipeline.execute()
        if return_list:
            return results
        else:
            return dict(zip(hash_keys, results))

    # 批量获取string
    def batch_get_strings(self,pattern,return_list= False):
        """
        :param pattern: 键名匹配字符串 示例："a:*"
        :param return_list: 返回列表或字典 默认字典
        :return: 批量获取的键值对 若列表： ['value1', 'value2'] 若字典 {'key1': 'value1', 'key2': 'value2'}
        """
        return self._batch_get_strings(self._get_keys_by_pattern(pattern),return_list)

    # 批量获取hash
    def batch_get_hashes(self,pattern,return_list= False):
        """
        :param pattern: 键名匹配字符串 示例："a:*"
        :param return_list: 返回列表或字典 默认字典
        :return: 批量获取的键值对 若列表： [{dict1},{dict2}] 若字典 {'key1': {dict1}, 'key2': {dict2}}
        """
        return self._batch_get_hashes(self._get_keys_by_pattern(pattern),return_list)

if __name__ == '__main__':
    r = RedisClient()
    print(r._get_keys_by_pattern_low('a:*'))

    results = r.batch_get_strings('a:*',return_list=True)
    print(results)

    # 使用示例
    results = r.batch_get_hashes('user:*')
    print(results)