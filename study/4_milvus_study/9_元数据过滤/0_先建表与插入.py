import random
from datetime import datetime
from conn.milvus_conn import MilvusConn
from pymilvus import DataType

class VectorStoreWithMetadataFilter:
    def __init__(self):
        self.client = MilvusConn("aaa").client
        self.collection_name = "MetadataFilter"

    def create_collection(self):
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field("id", DataType.VARCHAR,max_length=64, is_primary=True)
        schema.add_field("text", DataType.VARCHAR,max_length=65535)
        schema.add_field("vector", DataType.FLOAT_VECTOR, dim=768)
        schema.add_field("source", DataType.VARCHAR, max_length=256)
        schema.add_field("category", DataType.VARCHAR, max_length=256)
        schema.add_field("timestamp", DataType.FLOAT)
        schema.add_field("views", DataType.INT64)
        schema.add_field("rating", DataType.FLOAT)
        schema.add_field("tags", DataType.ARRAY,
                         element_type=DataType.VARCHAR,
                         max_capacity=100, # 设置最大数组长度为100
                         max_length=50) # 设置数组元素最大长度为50
        schema.add_field("author", DataType.VARCHAR, max_length=256)
        schema.add_field("is_public", DataType.BOOL)
        index_params = self.client.prepare_index_params()
        index_params.add_index(
            field_name="vector",
            index_type="IVF_FLAT",
            metric_type="COSINE",
            params={
                "nlist": 128,
            }
        )
        self.client.create_collection(collection_name=self.collection_name, schema=schema, index_params=index_params)
        print("创建集合成功")



    def add_chunks_with_rich_metadata(self):
        """添加包含丰富元数据的示例数据"""
        datas = [
            {
                "id": "doc_001",
                "text": "这是第一篇文档的内容，介绍了人工智能的基本概念",
                "vector": [random.random() for _ in range(768)],
                "source": "website_A",
                "category": "technology",
                "timestamp": datetime(2024, 1, 15).timestamp(),
                "views": 1500,
                "rating": 4.5,
                "tags": ["AI", "基础"],
                "author": "李四",
                "is_public": True
            },
            {
                "id": "doc_002",
                "text": "第二篇文档讨论机器学习的各种算法和应用场景",
                "vector": [random.random() for _ in range(768)],
                "source": "website_B",
                "category": "technology",
                "timestamp": datetime(2024, 1, 20).timestamp(),
                "views": 2800,
                "rating": 4.8,
                "tags": ["机器学习", "算法"],
                "author": "王五",
                "is_public": True
            },
            {
                "id": "doc_003",
                "text": "第三篇文档深入探讨深度学习在自然语言处理中的应用",
                "vector": [random.random() for _ in range(768)],
                "source": "website_C",
                "category": "academic",
                "timestamp": datetime(2024, 2, 5).timestamp(),
                "views": 900,
                "rating": 4.2,
                "tags": ["深度学习", "NLP"],
                "author": "张三",
                "is_public": False
            },
            {
                "id": "doc_004",
                "text": "第四篇文档是关于Python编程的基础教程",
                "vector": [random.random() for _ in range(768)],
                "source": "website_A",
                "category": "programming",
                "timestamp": datetime(2024, 2, 10).timestamp(),
                "views": 3500,
                "rating": 4.7,
                "tags": ["Python", "编程"],
                "author": "赵六",
                "is_public": True
            }
        ]

        # 插入数据
        result = self.client.upsert(collection_name=self.collection_name, data=datas)
        print("数据插入完成")
        return result


if __name__ == '__main__':
    vs = VectorStoreWithMetadataFilter()
    vs.create_collection()
    vs.add_chunks_with_rich_metadata()

