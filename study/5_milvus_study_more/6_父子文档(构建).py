from conn import milvus_conn
from pymilvus import DataType
from milvus_model.hybrid import BGEM3EmbeddingFunction
from datetime import datetime
from tqdm import tqdm
from utils.general_utils.globle_util import gen_hash
from doc_process import parent_son_doc_process # 导入父子文本预处理模块

# 定义 VectorStore 类，封装向量存储和检索功能
class VectorStore:
    # 初始化方法，设置向量存储的基本参数
    def __init__(self):
        # 设置 Milvus 集合名称
        self.collection_name = "edurag"
        # 初始化 BGE-M3 嵌入函数
        self.embedding_function = BGEM3EmbeddingFunction()
        # 获取稠密向量的维度
        self.dense_dim = self.embedding_function.dim["dense"]
        print("稠密向量的维度:", self.dense_dim)
        # 初始化 Milvus 客户端，连接到指定主机和数据库
        self.client = milvus_conn.MilvusConn().client
        # 调用方法创建或加载 Milvus 集合
        self._create_collection_or_load()

    # 定义私有方法，创建或加载 Milvus 集合
    def _create_collection_or_load(self):
        if self.client.has_collection(self.collection_name):
            self.client.load_collection(self.collection_name)  # 加载集合
            return
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        schema.add_field(field_name="dense_vector", datatype=DataType.FLOAT_VECTOR, dim=self.dense_dim)
        schema.add_field(field_name="sparse_vector", datatype=DataType.SPARSE_FLOAT_VECTOR)
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        # 添加父块 ID 字段，VARCHAR 类型，最大长度 100
        schema.add_field(field_name="parent_id", datatype=DataType.VARCHAR, max_length=32)
        # 添加父块内容字段，VARCHAR 类型，最大长度 65535
        schema.add_field(field_name="parent_content", datatype=DataType.VARCHAR, max_length=65535)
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
    # 添加chunk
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

def insert2milvus():
    vs = VectorStore()
    loader = parent_son_doc_process.DocumentLoader()
    from datas.filepaths import PDFS_DIR
    chunks = loader.load_directory(PDFS_DIR)  # 先加载文件
    vs.add_chunks(chunks)  # 添加进collection


if __name__ == '__main__':
    insert2milvus()