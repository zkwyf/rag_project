from conn import milvus_conn
from pymilvus import DataType,AnnSearchRequest, WeightedRanker
from milvus_model.hybrid import BGEM3EmbeddingFunction
from datetime import datetime
from tqdm import tqdm
from utils.general_utils.globle_util import gen_hash
from doc_process import simple_doc_process

# 定义 VectorStore 类，封装向量存储和检索功能
class VectorStore:
    # 初始化方法，设置向量存储的基本参数
    def __init__(self):
        # 设置 Milvus 集合名称
        self.collection_name = "edurag_mix"
        # 初始化 BGE-M3 嵌入函数
        self.embedding_function = BGEM3EmbeddingFunction()
        # 获取稠密向量的维度
        self.dense_dim = self.embedding_function.dim["dense"]
        print("稠密向量的维度:", self.dense_dim)
        # 初始化 Milvus 客户端，连接到指定主机和数据库
        self.client = milvus_conn.MilvusConn().client
        # 调用方法创建或加载 Milvus 集合
        self.create_collection()

    def create_collection(self):
        if self.client.has_collection(self.collection_name):
            self.client.load_collection(self.collection_name) # 加载集合
            return
        # 创建集合 Schema，禁用自动 ID，启用动态字段
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        schema.add_field(field_name="dense_vector", datatype=DataType.FLOAT_VECTOR, dim=self.dense_dim)
        schema.add_field(field_name="sparse_vector", datatype=DataType.SPARSE_FLOAT_VECTOR)
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        index_params = self.client.prepare_index_params()
        index_params.add_index(
            field_name="dense_vector",
            index_type="IVF_FLAT",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
            params={
                "nlist": 128,  # 蔟块数
            }
        )
        # 为稀疏向量字段添加 SPARSE_INVERTED_INDEX 索引，度量类型为内积 (IP)
        index_params.add_index(
            field_name="sparse_vector",
            index_name="sparse_index",
            index_type="SPARSE_INVERTED_INDEX",
            metric_type="IP"
        )
        self.client.create_collection(collection_name=self.collection_name,
                                      schema=schema, index_params=index_params)  # 多传一个index_params参数

    # 整理稀疏向量
    def _prepare_sparse_vector(self, row):
        return {index: data for index, data in zip(row.indices,row.data)}

    # 添加chunk
    def add_chunks(self,chunks):
        texts = [chunk['text'] for chunk in chunks]
        embeddings = self.embedding_function.encode_documents(texts)
        datas =  []
        for chunk,dense,sparse in tqdm(zip(chunks,embeddings["dense"],embeddings["sparse"])):
            chunk["dense_vector"] = dense
            chunk["sparse_vector"] = self._prepare_sparse_vector(sparse)
            chunk["id"] = gen_hash(chunk["text"])
            chunk["timestamp"] = datetime.now().timestamp()
            datas.append(chunk)
        self.client.upsert(collection_name=self.collection_name, data=datas)


    # 定义方法，执行混合检索并重排序
    def hybrid_search(self, query, k=3):
        # 使用 BGE-M3 嵌入函数生成查询的嵌入
        query_embeddings = self.embedding_function([query])
        # 获取查询的稠密向量
        dense_query_vector = query_embeddings["dense"][0]
        # 初始化查询的稀疏向量
        sparse_query_vector = query_embeddings["sparse"]._getrow(0)
        print("稀疏向量:", sparse_query_vector)
        sparse_query_vector = self._prepare_sparse_vector(sparse_query_vector)
        print("整理过的稀疏向量:", sparse_query_vector)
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

        # 创建加权排序器，稀疏向量权重 0.3，稠密向量权重 0.7
        ranker = WeightedRanker(0.3, 0.7)
        # 执行混合搜索，返回 Top-K 结果
        results = self.client.hybrid_search(
            collection_name=self.collection_name,
            reqs=[dense_request, sparse_request],
            ranker=ranker,
            limit=k,
            output_fields=["text", "source", "timestamp"]
        )[0]
        return results

def insert2milvus():
    vs = VectorStore()
    loader = simple_doc_process.DocumentLoader()
    from datas.filepaths import PDFS_DIR
    chunks = loader.load_directory(PDFS_DIR)  # 先加载文件
    vs.add_chunks(chunks)  # 添加进collection


if __name__ == '__main__':
    #insert2milvus() # 插入数据
    vs = VectorStore()
    a = vs.hybrid_search("如何使用langchain")
    print(a)

