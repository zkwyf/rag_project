# 负责线下插入数据用的
import doc_process
from managers import vectorstore

doc_process = doc_process.DocProcess() # 初始化文本处理实例
vs = vectorstore.VectorStore() # 初始化知识库实例

def process():
    # 1. 读取文本与分段
    chunks = doc_process.process()
    # 2. 调取vectorstore.addchunks
    vs.add_chunks( chunks)

if __name__ == '__main__':
    process()
