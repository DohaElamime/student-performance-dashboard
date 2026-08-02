import pandas as pd


def remove_duplicates(df):

    return df.drop_duplicates()


def fill_missing_values(df):

    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:

        df[column] = df[column].fillna(df[column].mean())

    return df


def clean_columns(df):

    df.columns = df.columns.str.strip()

    return df


def clean_dataset(df):

    df = clean_columns(df)

    df = remove_duplicates(df)

    df = fill_missing_values(df)

    return df