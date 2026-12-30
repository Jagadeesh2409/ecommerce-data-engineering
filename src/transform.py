import pandas as pd


def transform_customers(df):

    df = df.copy()

    # Standardize text columns
    df["full_name"] = df["full_name"].str.strip().str.title()

    df["email"] = df["email"].str.strip().str.lower()

    df["city"] = df["city"].str.strip().str.title()

    # Convert registration date
    df["registration_date"] = pd.to_datetime(
        df["registration_date"],
        errors="coerce"
    )

    return df

def transform_products(df):

    df = df.copy()

    # Standardize product names
    df["product_name"] = (
        df["product_name"]
        .str.strip()
        .str.lower()
    )

    # Convert price to numeric
    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    # Convert rating to nullable integer
    df["rating"] = df["rating"].astype("Int64")

    # Convert stock quantity to integer
    df["stock_quantity"] = df["stock_quantity"].astype("int64")

    return df 


def transform_categories(df):

    df = df.copy()

    # Standardize category name
    df["category_name"] = (
        df["category_name"]
        .str.strip()
        .str.lower()
    )

    # Standardize category description
    df["category_description"] = (
        df["category_description"]
        .str.strip()
        .str.lower()
    )

    # Convert average price to numeric
    df["average_price"] = pd.to_numeric(
        df["average_price"],
        errors="coerce"
    )

    return df



def transform_orders(df):

    df = df.copy()

    # Convert order date
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "total_amount",
        "discount_amount"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Convert quantity to integer
    df["quantity"] = df["quantity"].astype("int64")

    return df


def transform_payments(df):

    df = df.copy()

    # Standardize payment method
    df["payment_method"] = (
        df["payment_method"]
        .str.strip()
        .str.lower()
    )

    # Convert payment date
    df["payment_date"] = pd.to_datetime(
        df["payment_date"],
        errors="coerce"
    )

    # Convert transaction fee
    df["transaction_fee"] = pd.to_numeric(
        df["transaction_fee"],
        errors="coerce"
    )

    return df


def transform_data(data):

    transformed_data = {}

    transformed_data["categories"] = transform_categories(
        data["categories"]
    )

    transformed_data["customers"] = transform_customers(
        data["customers"]
    )

    transformed_data["products"] = transform_products(
        data["products"]
    )

    transformed_data["orders"] = transform_orders(
        data["orders"]
    )

    transformed_data["payments"] = transform_payments(
        data["payments"]
    )

    return transformed_data


def handle_order_quality(df):

    df = df.copy()

    # Rule 1: Missing total amount
    missing_total = df["total_amount"].isna()

    # Rule 2: Discount greater than total amount
    invalid_discount = (
        df["total_amount"].notna() &
        (
            df["discount_amount"] >
            df["total_amount"]
        )
    )

    # Identify rejected records
    rejected_mask = missing_total | invalid_discount

    # Keep valid records
    valid_orders = df.loc[
        ~rejected_mask
    ].copy()

    # Separate rejected records
    rejected_orders = df.loc[
        rejected_mask
    ].copy()

    # Add rejection reasons
    rejected_orders["rejection_reason"] = ""

    rejected_orders.loc[
        missing_total.loc[rejected_mask],
        "rejection_reason"
    ] = "Missing total_amount"

    rejected_orders.loc[
        invalid_discount.loc[rejected_mask],
        "rejection_reason"
    ] = "Discount greater than total_amount"

    return valid_orders, rejected_orders
