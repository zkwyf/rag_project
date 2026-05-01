import pandas as pd

df = pd.read_json('total_datas.json')
print(df.groupby('label').count())