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

    # 从左侧插入
    def lpush(self, key, *values):
        """
        :param key: 列表名称
        :param values: 值示例用法 lpush('my_list', 'value1', 'value2', 'value3')
        :return:
        """
        return self.client.lpush(key, *values)

    # 从右侧插入
    def rpush(self, key, *values):
        """
        :param key: 列表名称
        :param values: 值示例用法 rpush('my_list', 'value1', 'value2', 'value3')
        :return:
        """
        return self.client.rpush(key, *values)

    # 删除最左侧的元素
    def lpop(self, key):
        """
        :param key: 列表名称
        :return: 删除的元素
        """
        return self.client.lpop(key)

    # 删除最右侧的元素
    def rpop(self, key):
        """
        :param key: 列表名称
        :return: 删除的元素
        """
        return self.client.rpop(key)

    # 获取列表片段
    def lrange(self, key, start, stop):
        """
        :param key: 列表名称
        :param start: 开始索引
        :param stop: 结束索引
        :return: 列表片段
        """
        return self.client.lrange(key, start, stop)

    # 获取列表长度
    def llen(self, key):
        return self.client.llen(key)

    def lindex(self, key, index):
        """
        根据下标获取列表中的值
        :param key: 列表名称
        :param index: 下标索引（0表示第一个元素，-1表示最后一个元素）
        :return: 指定位置的元素值，如果索引越界返回None
        """
        return self.client.lindex(key, index)

    def expire(self,key, ex):
        """
        :param key: key名
        :param ex: 过期时间（秒）
        :return: True/False 成功或失败
        """
        return self.client.expire(key, ex)

if __name__ == '__main__':
    r = RedisClient()

    # 注意：列表操作有左（Left）和右（Right）之分

    # 1. 从左侧插入（LPUSH）
    r.lpush('tasks', 'task1', 'task2', 'task3')  # 列表顺序: ['task3', 'task2', 'task1']
    lst = ['task1', 'task2', 'task3']
    r.lpush('tasks', *lst)

    # 2. 从右侧插入（RPUSH）
    r.rpush('messages', 'msg1', 'msg2', 'msg3')  # 列表顺序: ['msg1', 'msg2', 'msg3']

    # 3. 从左侧弹出（LPOP - 移除并返回）
    task = r.lpop('tasks')
    print(task)  # 输出: task3

    # 4. 从右侧弹出（RPOP）
    msg = r.rpop('messages')
    print(msg)   # 输出: msg3

    # 5. 获取列表片段（LRANGE）
    # 0到-1表示获取所有元素
    all_tasks = r.lrange('tasks', 0, -1)
    print(all_tasks)  # 输出: ['task2', 'task1']

    # 6. 获取列表长度
    length = r.llen('tasks')
    print(length)  # 输出: 2

    # 7. 根据索引获取列表中的值
    print(r.lindex('tasks', 0))

    # 8. 设置过期时间（EXPIRE）
    r.expire('tasks', 3600)