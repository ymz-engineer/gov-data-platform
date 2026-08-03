from etl.mysql_reader import read_person
from etl.pg_writer import write_person
from utils.validator import check_dataframe
from utils.logger import logger
from common.sync_result import SyncResult
from etl.transform_person import transform_person
from utils.task_log import (
    get_last_time,
    update_last_time
)


def main():

    logger.info("==========================")
    logger.info("ETL任务开始")


    result = SyncResult()


    try:

        # 任务名称
        task_name = "mysql_to_pg_person"


        # 1. 获取上次同步时间
        person_last_time = get_last_time(
            task_name
        )


        logger.info(
            f"上次同步时间:{person_last_time}"
        )


        # 2. 增量读取MySQL
        logger.info(
            "开始增量读取MySQL数据..."
        )


        df = read_person(
            person_last_time
        )


        result.read_count = len(df)


        logger.info(
            f"读取成功，共{len(df)}条数据"
        )


        # 3. 没有数据直接结束
        if df.empty:

            logger.info(
                "没有新增数据，任务结束"
            )

            result.success()

            logger.info(
                result.show()
            )

            return



        # 4. 数据校验
        check_dataframe(df)


        logger.info(
            "数据校验通过"
        )



        # 5. 数据转换
        logger.info(
            "开始数据转换..."
        )


        df = transform_person(df)



        # 6. 写入PG
        logger.info(
            "开始写入PostgreSQL..."
        )


        write_person(df)


        result.write_count = len(df)


        logger.info(
            f"写入成功，成功写入{len(df)}条数据"
        )



        # 7. 更新水位
        max_time = df["update_time"].max()


        update_last_time(
            task_name,
            max_time
        )


        logger.info(
            f"同步水位更新:{max_time}"
        )



        # 8. 任务成功
        result.success()


        logger.info(
            "ETL任务完成"
        )


        logger.info(
            result.show()
        )



    except Exception as e:


        logger.error(
            "ETL任务失败"
        )


        logger.exception(e)


        raise



if __name__ == "__main__":

    main()