from conn import milvus_conn
from conn.llms import get_embeddings_model as get_embedding_model
from doc_process import simple_doc_process
from utils.general_utils.globle_util import gen_hash
from datetime import datetime
from tqdm import tqdm
from pymilvus import DataType

# 定义 VectorStore 类，封装向量存储和检索功能
class VectorStore:

    # 初始化方法，设置向量存储的基本参数
    def __init__(self):
        # 设置 Milvus 集合名称
        self.collection_name = "sp"
        self.embedding_function = get_embedding_model()
        # 向量的维度
        self.dim = 768
        # 初始化 Milvus 客户端，连接到指定主机和数据库
        self.client = milvus_conn.MilvusConn().client
        # 调用方法创建或加载 Milvus 集合
        self.create_collection()

    # 定义私有方法，创建或加载 Milvus 集合
    def create_collection(self):
        # 创建集合 Schema，禁用自动 ID，启用动态字段
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        schema.add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        index_params = self.client.prepare_index_params()
        index_params.add_index(
            field_name="vector",
            index_type="IVF_FLAT",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
            params={
                "nlist": 128,  # 蔟块数
            }
        )
        self.client.create_collection(collection_name=self.collection_name,
                                      schema=schema, index_params=index_params)  # 多传一个index_params参数
    # 添加chunk
    def add_chunks(self,chunks):
        texts = [chunk['text'] for chunk in chunks]
        embeddings = self.embedding_function.embed_documents(texts) # 用embedding_function进行向量化
        datas = []
        for chunk, vector in tqdm(zip(chunks, embeddings)):
            chunk["vector"] = vector
            chunk["id"] = gen_hash(chunk["text"])
            chunk["timestamp"] = datetime.now().timestamp()
            datas.append(chunk)
        self.client.upsert(collection_name=self.collection_name, data=datas)

def insert2milvus():
    vs = VectorStore()
    loader = simple_doc_process.DocumentLoader()
    from datas.filepaths import PDF_DIR
    chunks = loader.load_directory(PDF_DIR)  # 先加载文件
    vs.add_chunks(chunks)  # 添加进collection


if __name__ == '__main__':
    insert2milvus()