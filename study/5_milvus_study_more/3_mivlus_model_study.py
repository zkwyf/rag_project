from milvus_model.hybrid import BGEM3EmbeddingFunction

from datas import filepaths as fp
embedding_function = BGEM3EmbeddingFunction(
    model_name=fp.BGE_BASE_ZH,
) # 创建嵌入模型
embeddings = embedding_function.encode_documents(["hello world"])
print( embeddings)

print(len(embeddings["dense"][0])) # 稠密向量
print("-"*50)
print(embeddings["sparse"]._getrow(0)) # 稀疏向量
