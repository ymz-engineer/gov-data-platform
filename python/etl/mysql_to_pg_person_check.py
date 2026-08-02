
from etl.mysql_reader import read_person
from etl.pg_writer import write_person
from utils.validator import check_dataframe
from utils.logger import  logger


def main():
    logger.info("==========================")
    logger.info("ETL任务开始")
    try:
        logger.info("开始读取MySQL数据...")
        df = read_person()

        logger.info(f"读取成功，共{len(df)}条数据")
        check_dataframe(df)

        logger.info("数据校验通过")
        logger.info("开始写入PostgreSQL...")

        write_person(df)
        logger.info(f"写入成功，成功写入{len(df)}条数据")
        logger.info(  "ETL任务完成")
    except Exception as e:

        logger.error(
            "ETL任务失败"
        )

        logger.exception(e)

        raise


if __name__ == "__main__":
    main()