import random
from datetime import datetime
from conn.milvus_conn import MilvusConn


class VectorStore:
    def __init__(self):
        self.client = MilvusConn("aaa").client
        self.collection_name = "demo3"

    def add_chunks(self):
        # 使用列表字典形式准备数据
        datas = [
            {
                "id": "doc_001",
                "text": "这是第一篇文档的内容，介绍了人工智能的基本概念",
                "vector": [random.random() for _ in range(768)],
                "source": "website_A",
                "timestamp": datetime.now().timestamp()
            },
            {
                "id": "doc_002",
                "text": "第二篇文档讨论机器学习的各种算法和应用场景",
                "vector": [random.random() for _ in range(768)],
                "source": "website_B",
                "timestamp": datetime.now().timestamp(),
            },
            {
                "id": "doc_003",
                "text": "第三篇文档深入探讨深度学习在自然语言处理中的应用",
                "vector": [random.random() for _ in range(768)],
                "source": "website_C",
                "timestamp": datetime.now().timestamp(),
                "author": "张三"  # 动态字段示例
            }
        ]
        # 插入数据
        # result = self.client.insert(collection_name=self.collection_name, data=datas)
        # insert：插入数据，如果有重复主键，则报错，插不进去。


        result = self.client.upsert(collection_name=self.collection_name, data=datas)
        # upsert: 如果有重复主键，则更新，否则插入
        # 劣势：每次要匹配一下主键重复，比insert速度略慢。
        print(result)

if __name__ == '__main__':
    vs = VectorStore()
    vs.add_chunks()

