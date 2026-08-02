def check_dataframe(df):

    print("="*60)

    print("数据检查")

    print(f"数据量:{len(df)}")

    print("字段:")
    print(df.columns.tolist())


    if df.empty:
        raise Exception("数据为空")


    print("数据检查通过")

    print("="*50)