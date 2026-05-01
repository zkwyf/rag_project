import pymysql
from env.serect import MYSQL_PASSWORD

myconn = pymysql.connect(
    host="sh-cdb-au3ihb5u.sql.tencentcdb.com", # 数据库所在服务器的ip地址
    port=24996, # mysql数据库的端口号
    user="root", # 数据库用户名
    password=MYSQL_PASSWORD, # 数据库密码
    database="aaa", # 数据库名称
)

print(myconn)



# 批量插入 + sql语句与数据分离
cursor = myconn.cursor() # 创建游标
sql = "insert into person (id,name,age) values (%s,%s,%s)" # sql语句
ds = [(4,'aaa',12),(2,'bbb',13),(3,'ccc',14)] # 数据
# 数据是列表，列表中每个元素是元组，元组中元素是数据，元组中元素的顺序要与sql语句中的字段顺序一致

cursor.executemany(sql,ds) # 批量插入
myconn.commit() # 提交
cursor.close() # 关闭游标
myconn.close() # 关闭连接