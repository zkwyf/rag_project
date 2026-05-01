from utils.doc_utils.text_splitters_utils import get_text_splitter
from utils.doc_utils.doc_reader_utils import DOC_READERS
import os

class DocumentLoader:

    def __init__(self):
        self.text_splitter = get_text_splitter()

    # 加载单个文件
    def load_one_file(self, file_path):
        file_extension = os.path.splitext(file_path)[1].lower()
        file_name = os.path.basename(file_path)
        text = DOC_READERS[file_extension](file_path)
        chunks = self.text_splitter.split_text(text)
        for chunk in chunks:
            yield {
                "text": chunk,
                "source": file_name
            }
    # 加载目录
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
    print(type(chunks[0]))