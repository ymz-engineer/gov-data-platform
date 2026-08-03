import pandas as pd


def transform_person(df):

    # 字段改名
    df.rename(
        columns={
            "name": "person_name",
            "age": "person_age"
        },
        inplace=True
    )


    return df