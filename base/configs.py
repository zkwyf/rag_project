# 全局常量管理

C = 12  # 向量检索(召回)的文档数量
K = 3  # 重排序之后出来最终文档数量

SPARSE_WEIGHT = 0.3 # 稀疏向量的权重
DENSE_WEIGHT = 0.7 # 稠密向量的权重

HISTORY_NUMBER = 3 # 加载会话历史记录的条数(最近3条)
SHOW_HISTORY_NUMBER = 12 # 显示会话历史记录的条数(最近12条)

PARENT_CHUNK_SIZE = 2048 # 父文档的切分大小
CHILD_CHUNK_SIZE = 512 # 子文档的切分大小
PARENT_CHUNK_OVERLAP = 64 # 父文档的切分重叠大小
CHILD_CHUNK_OVERLAP = 62 # 子文档的切分重叠大小