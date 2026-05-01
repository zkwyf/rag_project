import random
from datetime import datetime
from conn.milvus_conn import MilvusConn
from pymilvus import DataType

class VectorStore:
    def __init__(self):
        self.client = MilvusConn("demo").client
        self.collection_name = "partition_study"
        # 定义分区名称映射
        self.partitions = {
            "website_A": "partition_website_A",
            "website_B": "partition_website_B",
            "website_C": "partition_website_C",
        }

    def init(self):
        self.create_collection()
        self.create_partitions()

    def create_collection(self):
        # 创建集合 Schema，禁用自动 ID，启用动态字段
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        schema.add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        index_params = self.client.prepare_index_params()
        index_params.add_index( # 向量创建自动索引
            field_name="vector",
            index_type="AUTOINDEX",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
        )
        self.client.create_collection(collection_name=self.collection_name,
                                      schema=schema,index_params=index_params) # 多传一个index_params参数

    def create_partitions(self):
        for source, partition_name in self.partitions.items():
            self.client.create_partition(self.collection_name, partition_name)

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
        # 按分区分别插入数据
        for data in datas:
            source = data["source"]
            partition_name = self.partitions.get(source, self.partitions["default"])
            # 插入到指定分区
            result = self.client.upsert(
                collection_name=self.collection_name,
                data=[data],  # 单条数据插入
                partition_name=partition_name  # 指定分区
            )
            print(f"数据插入成功 - ID: {data['id']}, 分区: {partition_name}, 结果: {result}")


    def search_with_partition(self, query_vector, partition_name):
        if partition_name not in self.partitions.values():
            partition_names = None
        else:
            partition_names = [partition_name]
        results = self.client.search(
            collection_name = self.collection_name,
            data = query_vector,
            anns_field="vector",
            search_params={"metric_type": "COSINE"},
            limit=3,
            output_fields=["id", "text", "source", "author"],  # 包括动态字段
            partition_names = partition_names
        )
        return  results


if __name__ == '__main__':
    vs = VectorStore()
    # 1. 初始化
    # vs.init()
    # 2. 添加数据
    # vs.add_chunks()

    # 3. 示例搜索
    query_vector = [[random.random() for _ in range(768)]]
    results = vs.search_with_partition(query_vector, partition_name="partition_website_A")
    print(results)