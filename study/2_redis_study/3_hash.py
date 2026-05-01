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

    # 单独设置字段和值
    def hset(self, key, field, value):
        """
        :param key: key名
        :param field: 字段名
        :param value: 字段值
        :return: 1/0 成功或失败
        """
        return self.client.hset(key, field, value)

    # 获取字段的值
    def hget(self, key, field):
        """
        :param key: key名
        :param field: 字段名
        :return: 字段值
        """
        return self.client.hget(key, field)

    # 获取所有字段名
    def hkeys(self, key):
        return self.client.hkeys(key)

    # 一次性设置多个字段
    def hmset(self, key, mapping):
        """
        :param key: key名
        :param mapping: 字典 示例: {'name': '张三', 'age': 28}
        :return: int 插入的字段数
        """
        return self.client.hset(key, mapping= mapping)

    # 获取所有字段和值（返回字典）
    def hgetall(self, key):
        """
        :param key: key名
        :return: 字典 示例: {'name': '张三', 'age': 28}
        """
        return self.client.hgetall(key)

    # 删除字段
    def hdel(self, key, field):
        """
        :param key: key名
        :param field: 字段名
        :return: 删除的字段数量
        """
        return self.client.hdel(key, field)

    # 设置过期时间
    def expire(self,key, ex):
        """
        :param key: key名
        :param ex: 过期时间（秒）
        :return: True/False 成功或失败
        """
        return self.client.expire(key, ex)

    # client.delete 整个删除

if __name__ == "__main__":
    # 创建 Redis 客户端
    r = RedisClient()

    # 1. 设置字段和值
    print(r.hset('user:1001', 'name', '李四'))
    r.hset('user:1001', 'age', 30)
    r.hset('user:1001', 'email', 'lisi@example.com')

    # 2. 一次性设置多个字段
    print(r.hmset('user:1002', {'name': '王五', 'age': 25, 'city': '北京'}))

    # 3. 获取单个字段
    print(r.hget('user:1001', 'name'))  # 输出: 李四

    # 4. 获取所有字段和值（返回字典）
    user_info = r.hgetall('user:1001')
    print(user_info)  # 输出: {'name': '李四', 'age': '30', 'email': 'lisi@example.com'}

    # 5. 获取所有字段名
    print(r.hkeys('user:1001'))  # 输出: ['name', 'age', 'email']

    # 6. 删除字段
    print(r.hdel('user:1001', 'email'))


    # 7. 设置过期时间
    print(r.expire('user:1002', 3600))