# 导入 Redis 客户端
import redis
from base import config_gen as cfg

class RedisClient:
    def __init__(self):
        self.client = redis.Redis(
            host=cfg.REDIS.HOST,
            port=cfg.REDIS.PORT,
            password=cfg.REDIS.PASSWORD,
            db=1,
            decode_responses=True # 设置返回结果为字符串
        )

if __name__ == '__main__':
    r = RedisClient()
    # 随便ping一下
    #print(r.client.ping())

    #r.client.hset('key', 'field1', 'value1')
    # d = {
    #     "query": "萨达萨ssss达萨达",
    #     "session_id": "sss",
    #     "max_token": 3
    # }
    #r.client.hset('query', mapping= d)
    # 把query整个删掉
    #r.client.delete('query')


    # l = [5,6,7,8]
    # #r.client.rpush('l2', *l)
    # #print(r.client.rpop('l2'))
    # print(r.client.lrange('l2', 0, -1))
    # print(r.client.lindex('l2', 2))
    #r.client.set('key:k1', 'value1')
    r.client.set('key:k3:23', 'value55')
    r.client.set('key', 'value44')
    #print(r.client.get('key:k3'))