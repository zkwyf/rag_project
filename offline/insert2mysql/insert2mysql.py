
from datas.filepaths import JPCSV
import pandas as pd
from managers.mysql_manager import QuestionManager

qm = QuestionManager()

# 读取csv文件
def read_csv():
    df = pd.read_csv(JPCSV)
    df.columns = ['subject_name', 'question', 'answer'] # 修改列名
    ds = df.to_dict(orient='records')
    return ds


def process():
    ds = read_csv()
    qm.insert_questions(ds)

if __name__ == '__main__':
    process()