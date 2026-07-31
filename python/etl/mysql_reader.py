import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from config.config import MYSQL


def read_person():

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

        sql = """
        SELECT
            id,
            name,
            gender,
            age,
            dept,
            update_time
        FROM person
        """

        df = pd.read_sql(sql, engine)

        return df
    except Exception as e:

        print("读取MySQL失败")

        print(e)

        raise