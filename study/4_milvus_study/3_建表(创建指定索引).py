from pymilvus import DataType
from conn.milvus_conn import MilvusConn

class VectorStore:
    def __init__(self):
        self.client = MilvusConn("demo").client
        self.collection_name = "demo4"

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
                "nlist": 128, # 蔟块数
            }
        )
        self.client.create_collection(collection_name=self.collection_name,
                                      schema=schema,index_params=index_params) # 多传一个index_params参数

if __name__ == '__main__':
    vs = VectorStore()
    vs.create_collection()