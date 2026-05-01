import random
from conn.milvus_conn import MilvusConn

class VectorStoreWithMetadataFilter:

    def __init__(self):
        self.client = MilvusConn("demo").client
        self.collection_name = "MetadataFilter"

    def search_with_metadata_filters(self, query_vector):
        # 基本相等过滤
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_param={"metric_type": "cosine", "params": {"nprobe": 10}},
            limit=5,
            filter='source == "website_A"',  # 字符串相等过滤
            output_fields=["id", "text", "source", "category", "timestamp", "views", "rating", "tags", "author", "is_public"]
        )
        return results


if __name__ == '__main__':
    vs = VectorStoreWithMetadataFilter()
    # 生成测试查询向量
    query_vector = [random.random() for _ in range(768)]
    # 演示各种元数据过滤搜索
    results = vs.search_with_metadata_filters(query_vector)
    print(results)


