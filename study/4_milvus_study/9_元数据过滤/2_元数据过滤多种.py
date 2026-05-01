import random
from datetime import datetime
from conn.milvus_conn import MilvusConn


class VectorStoreWithMetadataFilter:
    def __init__(self):
        self.client = MilvusConn("demo").client
        self.collection_name = "MetadataFilter"

    def search_with_metadata_filters(self, query_vector):
        """演示各种元数据过滤查询"""

        print("=== 元数据过滤查询示例 ===\n")

        # 1. 基本相等过滤
        print("1. 搜索特定来源的文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='source == "website_A"'  # 字符串相等过滤
        )
        print(f"  结果数量: {len(results[0])}\n")
        print( results)

        # 2. 数值范围过滤
        print("2. 搜索浏览量大于2000的文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='views > 2000'  # 数值比较
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)

        # 3. 多条件组合过滤 (AND)
        print("3. 搜索技术类且评分高于4.5的文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='category == "technology" and rating > 4.5'  # AND 条件
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)

        # 4. 时间范围过滤
        print("4. 搜索2024年2月之后的文档:")
        start_timestamp = datetime(2024, 2, 1).timestamp()
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter=f'timestamp >= {start_timestamp}'  # 时间戳过滤
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)

        # 5. 布尔值过滤
        print("5. 搜索公开的文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='is_public == true'  # 布尔值过滤
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)

        # 6. IN 操作符过滤
        print("6. 搜索特定多个作者的文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='author in ["李四", "王五"]'  # IN 操作符
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)

        # 7. 字符串包含过滤 (LIKE)
        print("7. 搜索作者姓名包含'张'的文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='author like "张%"'  # 模糊匹配
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)

        # 8. 复杂组合条件 (OR + AND)
        print("8. 搜索编程类或评分>4.6的公开文档:")
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "L2", "params": {"nprobe": 10}},
            limit=5,
            filter='(category == "programming" or rating > 4.6) and is_public == true'  # 复杂条件
        )
        print(f"  结果数量: {len(results[0])}\n")
        print(results)



if __name__ == '__main__':
    vs = VectorStoreWithMetadataFilter()
    query_vector = [random.random() for _ in range(768)]
    # 演示各种元数据过滤搜索
    vs.search_with_metadata_filters(query_vector)

