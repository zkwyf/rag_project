from conn.milvus_conn import MilvusConn

class VectorStoreWithMetadataFilter:
    def __init__(self):
        self.client = MilvusConn("aaa").client
        self.collection_name = "MetadataFilter"

    def delete_with_metadata_filter(self):
        self.client.delete( # 删除
            collection_name=self.collection_name,
            filter='rating < 5.0 and is_public == false'
        )

if __name__ == '__main__':
    vs = VectorStoreWithMetadataFilter()
    vs.delete_with_metadata_filter()


