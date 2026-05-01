from utils.doc_utils.doc_reader_utils import DOC_READERS
from utils.doc_utils.text_splitters_utils import get_text_splitter
from base import configs as cfg
import os

# zzz
class DocumentLoader:

    def __init__(self):

        # 用不同的参数初始化两个切块器
        self.child_text_splitter = get_text_splitter(
            chunk_size=cfg.CHILD_CHUNK_SIZE,
            chunk_overlap=cfg.CHUNK_OVERLAP
        )
        self.parent_text_splitter = get_text_splitter(
            chunk_size=cfg.PARENT_CHUNK_SIZE,
            chunk_overlap=cfg.CHUNK_OVERLAP
        )

    def load_one_file(self, file_path):
        file_extension = os.path.splitext(file_path)[1].lower()
        file_name = os.path.basename(file_path) # 获取文件名
        text = DOC_READERS[file_extension](file_path) # 读取文件
        docs = self.parent_text_splitter.split_text(text) # 用父切块器切块

        for i, doc in enumerate(docs):
            child_docs = self.child_text_splitter.split_text(doc) # 用子切块器切块
            for j, child_doc in enumerate(child_docs):
                yield {
                    "text": child_doc, # 子块的内容
                    "source": file_name, # 源文件名
                    "parent_id": f'parent_{i}', # 父块的id
                    "parent_content": doc # 父块的内容
                }

    # 该方法不用变
    def load_directory(self, directory_path):
        chunks = []
        for file_name in os.listdir(directory_path):
            file_path = os.path.join(directory_path, file_name)
            if os.path.isfile(file_path):
                for chunk in self.load_one_file(file_path):
                    chunks.append(chunk)
        return chunks

if __name__ == '__main__':
    from datas.filepaths import PDFS_DIR
    #p = r'D:\workspace\pythonworkspace\chuanzhi\rag_project\datas\files\ai_data\LLM基础知识.pdf'
    loader = DocumentLoader()
    chunks = loader.load_directory(PDFS_DIR)
    print(len(chunks))
    print(chunks[0])