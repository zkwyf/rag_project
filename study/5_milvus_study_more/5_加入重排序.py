
from conn.milvus_conn import MilvusConn
from pymilvus import DataType
from utils.general_utils import globle_util as gu
from datetime import datetime
from tqdm import tqdm
from milvus_model.hybrid import BGEM3EmbeddingFunction
from datas import filepaths as fp
from pymilvus import AnnSearchRequest,WeightedRanker
from conn import rerank_conn




class VectorStore:

    def __init__(self):
        self.client = MilvusConn('aaa').client
        self.collection_name = "edurag_mix1"
        self.emb_model = BGEM3EmbeddingFunction(
            model_name = fp.BGE_BASE_ZH, # 本地路径
        ) # 创建嵌入模型
        self.rerank_model = rerank_conn.ReRank() # 创建rerank模型

    # 建表的方法
    def create_collection(self):
        # 先定义schema
        schema = self.client.create_schema(enable_dynamic_field=True)
        schema.add_field(field_name="id", datatype=DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field(field_name="text", datatype=DataType.VARCHAR, max_length=65535)
        schema.add_field(field_name="dense_vector", datatype=DataType.FLOAT_VECTOR, dim=768) # 稠密向量
        schema.add_field(field_name="sparse_vector", datatype=DataType.SPARSE_FLOAT_VECTOR) # 稀疏向量
        schema.add_field(field_name="source", datatype=DataType.VARCHAR, max_length=256)
        schema.add_field(field_name="timestamp", datatype=DataType.FLOAT)
        # 然后定义索引参数
        index_params = self.client.prepare_index_params()  # 先初始化索引参数配置
        index_params.add_index(
            field_name="dense_vector",
            index_type="AUTOINDEX",
            metric_type="IP",  # 距离度量方式，用内积
        )
        index_params.add_index(
            field_name="sparse_vector",
            index_type="SPARSE_INVERTED_INDEX",
            metric_type="IP",  # 距离度量方式，用内积
        )
        self.client.create_collection(self.collection_name, schema=schema, index_params=index_params)

    # 整理稀疏向量
    def _prepare_sparse_vector(self, row):
        # row代表一个文档的稀疏向量
        # (1,23) 0.54
        # (1,52) 0.58
        # ->
        # { (1,23): 0.54, (1,52): 0.58}
        return {key: value for key, value in zip(row.indices, row.data)}

    def add_chunks(self, chunks):
        """
        :param chunks: 列表包含字典
        [{"text":xxx,"source":xxx}]
        """
        #[{dense: [文档1稠密向量，文档2稠密向量，文档3稠密向量]}, ], sparse: [稀疏向量1，]}]
        embeddings = self.emb_model.encode_documents([chunk["text"] for chunk in chunks])
        datas = []
        for chunk, dense, sparse  in tqdm(zip(chunks, embeddings["dense"], embeddings["sparse"])):
            d = {
                "id": gu.gen_hash(chunk["text"]),
                "text": chunk["text"],
                "dense_vector": dense,
                "sparse_vector": self._prepare_sparse_vector(sparse),
                "source": chunk["source"],
                "timestamp": datetime.now().timestamp()  # 时间戳
            }
            datas.append(d)

        self.client.upsert(collection_name=self.collection_name, data=datas)

    def hybrid_search(self, query, c=4,k=2):
        # c: 召回出来的候选数量
        # k: 最终精排后的top k
        emb_dict = self.emb_model.encode_documents([query])
        # 0. 产生稀疏与稠密的query向量
        dense_vector = emb_dict['dense'][0]
        sparse_vector = self._prepare_sparse_vector(emb_dict['sparse']._getrow(0))

        # 1. 产生2个搜索请求(稀疏搜索与稠密搜索)
        sparse_req = AnnSearchRequest(
            data=[sparse_vector],
            anns_field="sparse_vector",
            param={"metric_type": "IP"},
            limit=c
        )
        dense_req = AnnSearchRequest(
            data=[dense_vector],
            anns_field="dense_vector",
            param={"metric_type": "IP"},
            limit=c
        )
        # 2. 然后声明一个加权排序实例
        ranker = WeightedRanker(0.3, 0.7) # （稀疏向量权重，稠密向量权重)
        # 3. 用client.hybrid_search混合检索
        results = self.client.hybrid_search(collection_name=self.collection_name,  # 集合名称
                                  reqs=[sparse_req, dense_req],  # 混合搜索请求
                                  ranker=ranker, # 加权排序实例
                                  limit=c,# 返回的Top-K
                                output_fields=["text"])


        docs = [result.entity['text'] for result in results[0]]
        print(len(docs))
        # 在重排一下
        docs = self.rerank_model.rerank(query, docs)[:k]
        return docs

if __name__ == '__main__':
    vs = VectorStore()
    #vs.create_collection()
    datas = [{
            "text": "今天天气真好",
            "source": "a"
        },
        {
            "text":"阿松大气真好,阿萨撒",
            "source": "b"
        },
        {
            "text":"今天天气真好你在",
            "source": "c"
        },
        {
            "text":"今天天气真好啊啊啊",
            "source": "c"
        },
        {
            "text":"今天天气真好水水水水水",
            "source": "c"
        },
        {
            "text":"今天天气真好2241241241241",
            "source": "c"
        }
    ]
    #vs.add_chunks(datas)
    results = vs.hybrid_search("今天天气真好")
    print(results)