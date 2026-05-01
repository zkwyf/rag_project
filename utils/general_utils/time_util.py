import time
from utils.general_utils.loggers import logger

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time() # 开始时间
        result = func(*args, **kwargs) # 执行方法
        end = time.time() # 结束时间
        logger.info(f"方法：{func.__name__};耗时： {end - start:.3f}s")
        return result
    return wrapper


if __name__ == '__main__':
    @timer
    def test_func():
        time.sleep(1)
        return "Hello, World!"
    print(test_func())