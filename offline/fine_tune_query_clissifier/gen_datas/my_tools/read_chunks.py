
from conn import milvus_conn
from tqdm import tqdm
MC = milvus_conn.MilvusConn()



def get_all_chunks(batch_size=100):
    parent_ids = []
    """分批获取所有向量库中的chunks"""
    for chunks in tqdm(MC.get_all_chunks("edurag",batch_size=batch_size)):
        for c in chunks:
            if c['parent_id'] not in parent_ids:
                parent_ids.append(c['parent_id'])
                yield c['parent_content']


if __name__ == '__main__':
    for chunk in get_all_chunks():
        print(chunk)