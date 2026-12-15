
import pandas as pd
from pathlib import Path

DATA_FILE = Path("Dataset/SampleSuperstore.csv")


def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}. "
            "Check the CSV filename and Dataset folder."
        )

    df = pd.read_csv(DATA_FILE, encoding="latin1")

    # Remove unnecessary spaces from column names
    df.columns = df.columns.str.strip()

    required_columns = [
        "Order ID",
        "Order Date",
        "Customer ID",
        "Category",
        "Region",
        "Sales",
        "Profit",
        "Quantity"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns in dataset: {missing}")

    # Convert dates and numeric columns
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    for col in ["Sales", "Profit", "Quantity", "Discount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows with invalid important values
    df = df.dropna(
        subset=["Order Date", "Sales", "Profit", "Order ID"]
    )

    # Create date-related columns
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month_name()
    df["Month Number"] = df["Order Date"].dt.month
    df["Year Month"] = df["Order Date"].dt.to_period("M").astype(str)

    return df
