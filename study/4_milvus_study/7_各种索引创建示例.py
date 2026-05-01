from pymilvus import DataType
from conn.milvus_conn import MilvusConn

class VectorStore:
    def __init__(self):
        self.client = MilvusConn("demo").client
        self.collection_name = "index_samples"

    def create_collection(self):
        # 创建集合 Schema，禁用自动 ID，启用动态字段
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        #schema.add_field(field_name="FLAT", datatype=DataType.FLOAT_VECTOR, dim=768)
        # milvus一个collection最多只能有4个向量字段，所以此处先注释
        schema.add_field(field_name="IVF_FLAT", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="IVF_SQ8", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="IVF_PQ", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="HNSW", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        index_params = self.client.prepare_index_params()
        # index_params.add_index(
        #     field_name="FLAT",
        #     index_type="FLAT",  # 关键参数：自动索引
        #     metric_type="COSINE",  # 距离度量方式
        # )
        index_params.add_index( 
            field_name="IVF_FLAT",
            index_type="IVF_FLAT",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
            params={
                "nlist": 128, # 蔟块数
            }
        )
        index_params.add_index(
            field_name="IVF_SQ8",
            index_type="IVF_SQ8",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
            params={
                "nlist": 128, # 蔟块数
            }
        )
        index_params.add_index(
            field_name="IVF_PQ",
            index_type="IVF_PQ",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
            params={
                "nlist": 128, # 蔟块数
                "m": 8,  # PQ的子向量块数
                "nbits": 8, # PQ索引位数

            }
        )
        index_params.add_index(
            field_name="HNSW",
            index_type="HNSW",  # 关键参数：自动索引
            metric_type="COSINE",  # 距离度量方式
            params={
                "M": 30, # 节点最大邻居数
                "efConstruction": 360, # 构建时候选节点数
            }
        )



        self.client.create_collection(collection_name=self.collection_name,
                                      schema=schema,index_params=index_params) # 多传一个index_params参数

if __name__ == '__main__':
    vs = VectorStore()
    vs.create_collection()