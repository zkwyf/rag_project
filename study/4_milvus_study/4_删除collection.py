
from conn.milvus_conn import MilvusConn

client = MilvusConn("demo").client
client.drop_collection("demo1")

