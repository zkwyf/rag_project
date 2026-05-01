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

# 增
cursor = myconn.cursor() # 创建游标
sql = "insert into person (id,name,age) values (1,'aaa',12) "
cursor.execute(sql)
myconn.commit() # 提交
cursor.close() # 关闭游标
myconn.close() # 关闭连接


