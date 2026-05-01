from pymilvus import MilvusClient,DataType
from base import config_gen as cfg

# 前端：115.190.35.205:8000
class MilvusConn:
    def __init__(self,db_name='demo'):
        self.client = MilvusClient(uri=f"http://{cfg.MILVUS.HOST}:{cfg.MILVUS.PORT}",
                                   db_name=db_name)
    def close(self):
        self.client.close()


class VectorStore:
    def __init__(self):
        self.client = MilvusConn().client
        self.collection_name = "demo2"

    def create_collection(self):
        # 创建集合 Schema，禁用自动 ID，启用动态字段
        schema = self.client.create_schema(auto_id=False, enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        schema.add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR, dim=768)
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        self.client.create_collection(collection_name=self.collection_name, schema=schema)

if __name__ == '__main__':
    vs = VectorStore()
    vs.create_collection()