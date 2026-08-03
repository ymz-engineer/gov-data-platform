from sqlalchemy import create_engine,text
from sqlalchemy.engine import URL

from config.config import POSTGRES



def get_last_time(task_name):


    pg_url = URL.create(
        drivername="postgresql+psycopg2",
        username=POSTGRES["user"],
        password=POSTGRES["password"],
        host=POSTGRES["host"],
        port=POSTGRES["port"],
        database=POSTGRES["database"]
    )


    engine=create_engine(pg_url)


    sql="""

    select last_time

    from etl.task_log

    where task_name=:task_name

    """


    with engine.connect() as conn:

        result=conn.execute(
            text(sql),
            {
                "task_name":task_name
            }
        )

        row = result.fetchone()

        if row is None:
            raise Exception(
                f"任务不存在:{task_name}"
            )

        return row[0]



def update_last_time(task_name,last_time):


    pg_url = URL.create(
        drivername="postgresql+psycopg2",
        username=POSTGRES["user"],
        password=POSTGRES["password"],
        host=POSTGRES["host"],
        port=POSTGRES["port"],
        database=POSTGRES["database"]
    )


    engine=create_engine(pg_url)


    sql="""

    update etl.task_log

    set
    last_time=:last_time,
    status='SUCCESS',
    update_time=current_timestamp

    where task_name=:task_name

    """


    with engine.begin() as conn:

        conn.execute(
            text(sql),
            {
              "task_name":task_name,
              "last_time":last_time
            }
        )