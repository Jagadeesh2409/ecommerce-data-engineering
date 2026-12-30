import pandas as pd


def check_missing_values(data):

    print("\n========== MISSING VALUE REPORT ==========")

    for table_name, df in data.items():

        print(f"\nTable: {table_name}")

        missing = df.isnull().sum()

        missing = missing[missing > 0]

        if missing.empty:
            print("No missing values")

        else:
            print(missing)


def check_duplicate_ids(data):

    print("\n========== DUPLICATE ID REPORT ==========")

    for table_name, df in data.items():

        duplicates = df[df["id"].duplicated(keep=False)]

        if duplicates.empty:
            print(f"{table_name}: No duplicate IDs")

        else:
            print(f"{table_name}: Duplicate IDs found")
            print(duplicates)


def check_numeric_values(data):

    print("\n========== NUMERIC VALIDATION ==========")

    numeric_columns = {
        "categories": ["average_price"],
        "products": ["price", "stock_quantity", "rating"],
        "orders": ["total_amount", "quantity", "discount_amount"],
        "payments": ["transaction_fee"]
    }

    for table_name, columns in numeric_columns.items():

        df = data[table_name]

        for column in columns:

            negative_count = (df[column] < 0).sum()

            print(
                f"{table_name}.{column}: "
                f"{negative_count} negative values"
            )


def check_business_rules(data):

    print("\n========== BUSINESS RULE VALIDATION ==========")

    # Product rating
    products = data["products"]

    invalid_ratings = products[
        (products["rating"].notna()) &
        (
            (products["rating"] < 1) |
            (products["rating"] > 5)
        )
    ]

    print(f"Invalid product ratings: {len(invalid_ratings)}")

    # Order discount
    orders = data["orders"]

    invalid_discounts = orders[
        orders["total_amount"].notna() &
        (
            orders["discount_amount"] >
            orders["total_amount"]
        )
    ]

    print(f"Invalid order discounts: {len(invalid_discounts)}")
    print("\nInvalid discount records:")

    print(
    invalid_discounts[
        [
            "id",
            "total_amount",
            "discount_amount"
        ]
    ].head(10)
    )

    # Order quantity
    invalid_quantity = orders[
        orders["quantity"] <= 0
    ]

    print(f"Invalid order quantities: {len(invalid_quantity)}")


def check_foreign_keys(data):

    print("\n========== FOREIGN KEY VALIDATION ==========")

    # Orders -> Customers
    invalid_customers = data["orders"][
        ~data["orders"]["customer_id"].isin(
            data["customers"]["id"]
        )
    ]

    print(f"Invalid customer references: {len(invalid_customers)}")

    # Payments -> Orders
    invalid_orders = data["payments"][
        ~data["payments"]["order_id"].isin(
            data["orders"]["id"]
        )
    ]

    print(f"Invalid order references: {len(invalid_orders)}")

    # Products -> Categories
    invalid_categories = data["products"][
        ~data["products"]["category_id"].isin(
            data["categories"]["id"]
        )
    ]

    print(f"Invalid category references: {len(invalid_categories)}")    