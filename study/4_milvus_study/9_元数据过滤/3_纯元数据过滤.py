from conn.milvus_conn import MilvusConn

class VectorStoreWithMetadataFilter:
    def __init__(self):
        self.client = MilvusConn("demo").client
        self.collection_name = "MetadataFilter"

    def pure_metadata_query(self):
        """纯元数据查询（不涉及向量搜索）"""
        print("=== 纯元数据查询示例 ===\n")

        # 纯元数据查询,用query方法,不是search方法
        results = self.client.query(
            collection_name=self.collection_name, # 集合名称
            filter='rating >= 4.5 and is_public == true', # 过滤条件
            output_fields=["id", "author", "rating"]
        )
        return results

if __name__ == '__main__':
    vs = VectorStoreWithMetadataFilter()
    results = vs.pure_metadata_query()
    print( results)