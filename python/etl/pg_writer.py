from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from config.config import POSTGRES


def write_person(df):

    try:
        pg_url = URL.create(
            drivername="postgresql+psycopg2",
            username=POSTGRES["user"],
            password=POSTGRES["password"],
            host=POSTGRES["host"],
            port=POSTGRES["port"],
            database=POSTGRES["database"]
        )

        engine = create_engine(pg_url)

        df.to_sql(
            name="person",
            con=engine,
            schema="test",
            if_exists="append",
            index=False
        )
    except Exception as e:

        print("写入PG失败")

        print(e)

        raise