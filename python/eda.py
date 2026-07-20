import pandas as pd


def monthly_revenue(df):
    return (
        df.groupby("Month")["Revenue"]
        .sum()
        .reindex([
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December"
        ])
    )


def product_revenue(df):
    return (
        df.groupby("Product Name")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )


def category_revenue(df):
    return (
        df.groupby("Category")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )


def platform_revenue(df):
    return (
        df.groupby("Platform")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )


def location_revenue(df):
    return (
        df.groupby("Location")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )


def product_returns(df):
    return (
        df.groupby("Product Name")["Units Returned"]
        .sum()
        .sort_values(ascending=False)
    )


def discount_analysis(df):
    return (
        df.groupby("Discount")["Revenue"]
        .mean()
    )


def correlation_matrix(df):
    return df.select_dtypes(include="number").corr()


def kpis(df):
    return {
        "Total Revenue": df["Revenue"].sum(),
        "Net Revenue": df["Net Revenue"].sum(),
        "Units Sold": df["Units Sold"].sum(),
        "Units Returned": df["Units Returned"].sum(),
        "Average Discount": df["Discount"].mean(),
        "Average Return Rate": df["Return Rate"].mean()
    }