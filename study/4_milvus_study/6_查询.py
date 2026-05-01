
import random
from conn.milvus_conn import MilvusConn

class VectorStore:
    def __init__(self):
        self.client = MilvusConn("aaa").client
        self.collection_name = "demo3"

    def search_example(self):
        """搜索示例"""
        query_vector = [ [random.random() for _ in range(768)],[random.random() for _ in range(768)] ] # 可以同时搜索多个向量
        search_params = {"metric_type": "COSINE", # 度量方式要与创建索引时一致
                         "params": {"nprobe": 8}} # 搜索参数, nprobe: 搜索时同时搜索的蔟数
        results = self.client.search(
            collection_name=self.collection_name, # 集合名称
            data=query_vector, # 搜索向量
            anns_field="vector", # 搜索向量的字段名
            search_params = search_params,
            limit=3, # 搜索结果数量
            output_fields=["id", "text", "source", "author"]  # 搜索结果的字段，包括动态字段
        )
        return results

if __name__ == '__main__':
    vs = VectorStore()
    results = vs.search_example()
    print(type(results))
    from pymilvus.client.search_result import SearchResult
    print(list( results))
    print(len( results))
    print(results[0][0]['entity'])