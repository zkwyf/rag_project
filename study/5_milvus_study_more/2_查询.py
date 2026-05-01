from conn import milvus_conn
from conn.llms import get_embeddings_model

# 定义 VectorStore 类，封装向量存储和检索功能
class VectorStore:
    # 初始化方法，设置向量存储的基本参数
    def __init__(self):
        # 设置 Milvus 集合名称
        self.collection_name = "edurag_demo1"
        self.embedding_function = get_embeddings_model()
        # 向量的维度
        self.dim = 768
        # 初始化 Milvus 客户端，连接到指定主机和数据库
        self.client = milvus_conn.MilvusConn().client

    def search_example(self,query):
        """搜索示例"""
        query_vector = self.embedding_function.embed_query(query)
        search_params = {"metric_type": "COSINE", "params": {"nprobe": 8}} # 搜索参数, nprobe: 搜索时同时搜索的蔟数
        results = self.client.search(
            collection_name=self.collection_name,
            data=[query_vector],
            anns_field="vector",
            search_params =search_params,
            limit=3,
            output_fields=["id", "text", "source"]
        )
        return results[0]

if __name__ == '__main__':
    vs = VectorStore()
    results = vs.search_example("如何使用langchain")
    print(results)

