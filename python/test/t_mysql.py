import pymysql

from python.config.config import MYSQL

conn = pymysql.connect(
    host=MYSQL["host"],
    port=MYSQL["port"],
    user=MYSQL["user"],
    password=MYSQL["password"],
    database=MYSQL["database"],
    charset=MYSQL["charset"]
)

cursor = conn.cursor()

cursor.execute("SELECT VERSION();")

result = cursor.fetchone()

print(result)

cursor.close()
conn.close()