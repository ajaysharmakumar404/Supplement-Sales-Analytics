import pandas as pd


def load_clean_data(path):
    """
    Load cleaned dataset.
    """
    return pd.read_csv(path)


def dataset_shape(df):
    return df.shape


def missing_values(df):
    return df.isnull().sum()


def duplicate_rows(df):
    return df.duplicated().sum()


def unique_values(df):
    return pd.DataFrame({
        "Column": df.columns,
        "Unique Values": [df[col].nunique() for col in df.columns]
    })