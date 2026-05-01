
from conn.milvus_conn import MilvusConn
import random
from datetime import datetime

class VectorStore:
    def __init__(self):
        self.client = MilvusConn("aaa").client
        self.collection_name = "partitions_study"
        # 定义分区名称映射
        self.partitions = {
            "website_A": "partition_website_A",
            "website_B": "partition_website_B",
            "website_C": "partition_website_C",
        }

    # 1. 创建分区
    def create_partitions(self):
        for _, partition_name in self.partitions.items():
            self.client.create_partition(self.collection_name, # 集合名称
                                         partition_name) # 分区名称

    # 2. 指定分区插入数据
    def add_chunks(self):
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
            },
            {
                "id": "doc_004",
                "text": "第四篇文档详细介绍了计算机视觉在图像识别中的应用",
                "vector": [random.random() for _ in range(768)],
                "source": "website_A",
                "timestamp": datetime.now().timestamp(),
            },
            {
                "id": "doc_005",
                "text": "第五篇文档详细介绍了自然语言处理在文本分类中的应用",
                "vector": [random.random() for _ in range(768)],
                "source": "website_B",
                "timestamp": datetime.now().timestamp(),
            },

            {
                "id": "doc_006",
                "text": "第六篇文档详细介绍了计算机视觉在图像识别中的应用",
                "vector": [random.random() for _ in range(768)],
                "source": "website_C",
                "timestamp": datetime.now().timestamp(),
            },
        ]
        # 把这个列表按照分区名称进行分组，分成3个列表

        datas_map = self.return_datas_map(datas)

        # 减少io次数，一条一条数据插入则io次数=数据量，如果先分组，后批量插入，则io次数只是分区数量
        for key in datas_map:
            self.client.upsert(collection_name=self.collection_name,
                               data=datas_map[key],
                               partition_name=key) # 插入数据


    def return_datas_map(self,lst):
        datas_map = {
            'partition_website_A': [],
            'partition_website_B': [],
            'partition_website_C': []
        }
        for d in lst:
            datas_map[self.partitions[d['source']]].append(d)
            # 代码逻辑：
            # datas_map['partition_website_A'].append(d)
            # 'partition_website_A' = self.partitions['website_A']
            # 'website_A' = d['source]

        return datas_map


    # 3. 搜索
    def search_with_partition(self, query_vector, source):
        partition_name = self.partitions.get(source,'default')
        results = self.client.search(
            collection_name=self.collection_name,
            data = [query_vector], # 查询向量
            anns_field="vector",
            search_params={"metric_type": "COSINE"},
            limit=3, # 返回结果数量
            output_fields=["id", "text", "source", "author"],
            partition_names=[partition_name] # 指定分区
        )
        return results


if __name__ == '__main__':
    vs = VectorStore()
    # vs.create_partitions()
    # vs.add_chunks()
    results = vs.search_with_partition([random.random() for _ in range(768)], 'website_A')
    print( results)
    print(len( results[0]))