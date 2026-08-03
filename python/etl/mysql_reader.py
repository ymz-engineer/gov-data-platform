import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from config.config import MYSQL

def read_person(person_last_time):

    try:

        mysql_url = URL.create(
            drivername="mysql+pymysql",
            username=MYSQL["user"],
            password=MYSQL["password"],
            host=MYSQL["host"],
            port=MYSQL["port"],
            database=MYSQL["database"],
            query={
                "charset": MYSQL["charset"]
            }
        )

        engine = create_engine(mysql_url)

        sql = f"""
        SELECT
            id,
            name,
            gender,
            age,
            dept,
            update_time
        FROM person where update_time > '{person_last_time}'
        """

        df = pd.read_sql(sql, engine)

        return df
    except Exception as e:

        print("读取MySQL失败")

        print(e)

        raise