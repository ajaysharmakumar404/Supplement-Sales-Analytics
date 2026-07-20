import pandas as pd
import numpy as np


def load_data(path):
    """
    Load the dataset.
    """
    df = pd.read_csv(path)
    return df


def convert_date(df):
    """
    Convert Date column to datetime.
    """
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def remove_duplicates(df):
    """
    Remove duplicate records.
    """
    df.drop_duplicates(inplace=True)
    return df


def create_time_features(df):
    """
    Create date-based features.
    """
    df["Month"] = df["Date"].dt.month_name()
    df["Year"] = df["Date"].dt.year
    df["Quarter"] = df["Date"].dt.quarter
    df["Week"] = df["Date"].dt.isocalendar().week
    df["Day"] = df["Date"].dt.day_name()

    return df


def create_business_features(df):
    """
    Create business KPIs.
    """

    df["Return Rate"] = np.where(
        df["Units Sold"] == 0,
        0,
        df["Units Returned"] / df["Units Sold"]
    ).round(3)

    df["Revenue Per Unit"] = np.where(
        df["Units Sold"] == 0,
        0,
        df["Revenue"] / df["Units Sold"]
    ).round(2)

    df["Discount Amount"] = (
        df["Revenue"] * df["Discount"]
    ).round(2)

    df["Net Revenue"] = (
        df["Revenue"] * (1 - df["Discount"])
    ).round(2)

    return df


def save_data(df, path):
    """
    Save cleaned dataset.
    """
    df.to_csv(path, index=False)


def clean_data(input_path, output_path):
    """
    Complete cleaning pipeline.
    """

    df = load_data(input_path)

    df = convert_date(df)

    df = remove_duplicates(df)

    df = create_time_features(df)

    df = create_business_features(df)

    save_data(df, output_path)

    return df


if __name__ == "__main__":

    clean_data(
        "data/raw/Supplement_Sales_Weekly_Expanded.csv",
        "data/processed/cleaned_sales.csv"
    )

    print("Cleaning completed successfully!")