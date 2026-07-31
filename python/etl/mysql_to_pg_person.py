
from etl.mysql_reader import read_person
from etl.pg_writer import write_person


def main():
    print("=" * 60)
    print("开始读取MySQL数据...")
    df = read_person()
    print(f"读取成功，共{len(df)}条数据")
    print(df)
    print("=" * 60)
    print("开始写入PostgreSQL...")
    write_person(df)
    # print("数据同步成功！")
    print(f"写入成功，成功写入{len(df)}条数据")

if __name__ == "__main__":
    main()