from conn.milvus_conn import MilvusConn

# 需求：把评分高于4.6的文档的author改成"老王”

class VectorStoreWithMetadataFilter:
    def __init__(self):
        self.client = MilvusConn("aaa").client
        self.collection_name = "MetadataFilter"

    def upset_with_metadata_filter(self):
        # 1. 先通过元数据过滤得到要改的文档的id
        results = self.client.query(
            collection_name=self.collection_name,
            filter='rating > 4.6'
        )
        # 2. 可直接在result里修改数据
        #datas = [] # 甚至可以不用datas 列表
        for d in results:
            d['author'] = "老王"
            # datas.append( d)

        # 3. 调用upsert 方法
        self.client.upsert(collection_name=self.collection_name,data=results)

if __name__ == '__main__':
    vs = VectorStoreWithMetadataFilter()
    vs.upset_with_metadata_filter()