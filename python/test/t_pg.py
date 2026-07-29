import psycopg2

from python.config.config import POSTGRES
conn = psycopg2.connect(
    host=POSTGRES["host"],
    port=POSTGRES["port"],
    user=POSTGRES["user"],
    password=POSTGRES["password"],
    database=POSTGRES["database"]
)


print("PostgreSQL连接成功")


cursor = conn.cursor()


cursor.execute("select version();")


result = cursor.fetchone()


print(result)


cursor.close()

conn.close()


print("连接关闭")