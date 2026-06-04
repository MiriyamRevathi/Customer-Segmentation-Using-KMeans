"""Data preprocessing utilities for customer segmentation."""

import pandas as pd


def load_data(csv_path: str) -> pd.DataFrame:
    """Load customer data from a CSV file."""
    df = pd.read_csv(csv_path)
    return df


def check_missing(df: pd.DataFrame) -> pd.Series:
    """Return a summary of missing values in the dataset."""
    return df.isnull().sum()


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows and return a cleaned DataFrame."""
    return df.drop_duplicates().reset_index(drop=True)


def summary_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Return summary statistics for numeric columns."""
    return df.describe(include='all')


def format_currency(value: float) -> str:
    """Convert a numeric value into an Indian rupee formatted string."""
    return f"₹{value:,.0f}"


def add_formatted_income(df: pd.DataFrame, income_column: str = 'AnnualIncome') -> pd.DataFrame:
    """Create a currency-formatted income display column."""
    df = df.copy()
    df['AnnualIncomeDisplay'] = df[income_column].apply(format_currency)
    return df


def preprocess_data(csv_path: str) -> pd.DataFrame:
    """Load, clean, and enrich the customer dataset."""
    df = load_data(csv_path)

    missing = check_missing(df)
    if missing.sum() > 0:
        raise ValueError(f"Dataset contains missing values:\n{missing}")

    df = remove_duplicates(df)
    df = add_formatted_income(df)
    return df
