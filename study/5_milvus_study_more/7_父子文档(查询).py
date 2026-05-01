from conn import milvus_conn
from pymilvus import AnnSearchRequest, WeightedRanker
from milvus_model.hybrid import BGEM3EmbeddingFunction
from conn.rerank_conn import ReRank # 导入rerankmodel
from base import configs

class VectorStore:

    def __init__(self):
        # 设置 Milvus 集合名称
        self.collection_name = "edurag"
        self.embedding_function = BGEM3EmbeddingFunction()
        self.dense_dim = self.embedding_function.dim["dense"]
        print("稠密向量的维度:", self.dense_dim)

        self.rerank_model = ReRank() # 加载rerank模型

        self.client = milvus_conn.MilvusConn().client
        self.client.load_collection(self.collection_name) # 加载集合


    # 整理稀疏向量
    def _prepare_sparse_vector(self, row):
        return {index: data for index, data in zip(row.indices,row.data)}

    def hybrid_search_with_rerank(self, query, k=configs.RETRIEVAL_K, m=configs.CANDIDATE_M):
        # 使用 BGE-M3 嵌入函数生成查询的嵌入
        query_embeddings = self.embedding_function([query])
        # 获取查询的稠密向量
        dense_query_vector = query_embeddings["dense"][0]
        # 初始化查询的稀疏向量
        sparse_query_vector = self._prepare_sparse_vector(query_embeddings["sparse"]._getrow(0))

        # 创建稠密向量搜索请求
        dense_request = AnnSearchRequest(
            data=[dense_query_vector],
            anns_field="dense_vector",
            param={"metric_type": "COSINE", "params": {"nprobe": 10}},
            limit=k
        )
        # 创建稀疏向量搜索请求
        sparse_request = AnnSearchRequest(
            data=[sparse_query_vector],
            anns_field="sparse_vector",
            param={"metric_type": "IP", "params": {"nprobe": 5}},
            limit=k
        )

        # 创建加权排序器，稀疏向量权重 0.7，稠密向量权重 1.0
        ranker = WeightedRanker(0.7, 1.0)
        # 执行混合搜索，返回 Top-K 结果
        results = self.client.hybrid_search(
            collection_name=self.collection_name,
            reqs=[dense_request, sparse_request],
            ranker=ranker,
            limit=k,
            output_fields=["parent_content"]
        )[0]
        # 从子块中提取去重的父文档
        parent_docs = set([result["parent_content"] for result in results])

        return self.rerank_model.rerank(query, parent_docs)[:m]  # 重新排序并返回 Top-M 父文档


if __name__ == '__main__':
    vs = VectorStore()
    a = vs.hybrid_search_with_rerank("如何使用langchain")
    print(a)