from datas import filepaths as fp
import os
from utils.doc_utils import doc_reader_utils as dru
from utils.doc_utils.text_splitters_utils import get_text_splitter
from utils.general_utils.globle_util import gen_hash
from base import configs as cfg
'''
需求：要把目前的脚本改成先切父文档，再基于父子文档。
并且要以一个合适的方式记录并输出。

'''


class DocProcess:
    def __init__(self):
        # 需要两个文档切分工具的实例化，一个对应夫文档，一个对应子文档
        self.child_text_splitter = get_text_splitter(chunk_size=cfg.CHILD_CHUNK_SIZE, chunk_overlap=cfg.CHILD_CHUNK_OVERLAP) # 创建文本切分工具
        self.parent_text_splitter = get_text_splitter(chunk_size=cfg.PARENT_CHUNK_SIZE, chunk_overlap=cfg.PARENT_CHUNK_OVERLAP)  # 创建文本切分工具
        # 提示：父子文档的chunk_size实际工作是超参，是一个调参工作，结合文档及最终的效果立体化的做实验及评估

    # 切分文本
    def split_text(self,text,splitter):
        # 把splitter当作参数传过来，就可以实现基于不同的切分器进行不同的切断操作
        chunks = splitter.split_text(text)
        return chunks

    # 读数据
    def read_files(self,FILES_DIR = fp.PDF_DIR):
        texts = []
        for file_name in os.listdir(FILES_DIR):
            file_path = os.path.join(FILES_DIR, file_name)
            text = dru.extract_text_from_pdf(file_path) # 获取pdf文件的文本
            texts.append({'text': text, 'source': file_name})
        return texts

    # 处理数据(入口)
    def process(self):
        docs = self.read_files()
        chunks_list = []
        for d in docs:
            # 先切父文档
            parent_chunks = self.split_text(d['text'],self.parent_text_splitter)
            for parent_content in parent_chunks:
                # 再切子文档
                child_chunks = self.split_text(parent_content,self.child_text_splitter)
                for child_content in child_chunks:
                    chunk = {
                        'text': child_content,
                        'parent_id': gen_hash(parent_content), # 父文档id可以生成hash值来作为id
                        'parent_content': parent_content,
                        'source': d['source']
                    }
                    chunks_list.append(chunk) # 添加进列表
        return chunks_list

        #[{text:子文档内容,parent_id:父文档id,parent_content:父文档内容，source:'文件名'}]

if __name__ == '__main__':
    dp = DocProcess()
    chunks = dp.process()
    print(len(chunks))
    print(chunks[0])
    import json
    json.dump(chunks[0],open('chunks.json','w+',encoding='utf-8'),ensure_ascii=False,indent=4)