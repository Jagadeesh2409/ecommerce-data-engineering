# from src.extract import extract_data

# from src.validation import (
#     check_missing_values,
#     check_duplicate_ids,
#     check_numeric_values,
#     check_business_rules,
#     check_foreign_keys
# )


# def main():

#     data = extract_data()

#     check_missing_values(data)

#     check_duplicate_ids(data)

#     check_numeric_values(data)

#     check_business_rules(data)

#     check_foreign_keys(data)


# if __name__ == "__main__":
#     main()


# from src.extract import extract_data
# from src.transform import transform_customers


# def main():

#     data = extract_data()

#     customers = transform_customers(data["customers"])

#     print("\n--- Transformed Customers ---")

#     print(customers.head())

#     print("\nData types:")

#     print(customers.dtypes)


# if __name__ == "__main__":
#     main()


# from src.extract import extract_data
# from src.transform import transform_products


# def main():

#     data = extract_data()

#     products = transform_products(data["products"])

#     print("\n--- Transformed Products ---")

#     print(products.head(10))

#     print("\nData types:")

#     print(products.dtypes)

#     print("\nMissing values:")

#     print(products.isnull().sum())


# if __name__ == "__main__":
#     main()




# from src.extract import extract_data
# from src.transform import transform_categories


# def main():

#     data = extract_data()

#     categories = transform_categories(data["categories"])

#     print("\n--- Transformed Categories ---")
#     print(categories)

#     print("\nData types:")
#     print(categories.dtypes)

#     print("\nMissing values:")
#     print(categories.isnull().sum())


# if __name__ == "__main__":
#     main()




# from src.extract import extract_data
# from src.transform import transform_orders


# def main():

#     data = extract_data()

#     orders = transform_orders(data["orders"])

#     print("\n--- Transformed Orders ---")
#     print(orders.head(10))

#     print("\nData types:")
#     print(orders.dtypes)

#     print("\nMissing values:")
#     print(orders.isnull().sum())


# if __name__ == "__main__":
#     main()


# from src.extract import extract_data
# from src.transform import transform_payments


# def main():

#     data = extract_data()

#     payments = transform_payments(data["payments"])

#     print("\n--- Transformed Payments ---")
#     print(payments.head(10))

#     print("\nData types:")
#     print(payments.dtypes)

#     print("\nMissing values:")
#     print(payments.isnull().sum())


# if __name__ == "__main__":
#     main()


# from src.extract import extract_data
# from src.transform import transform_data


# def main():

#     # Extract
#     data = extract_data()

#     # Transform
#     transformed_data = transform_data(data)

#     print("\n========== TRANSFORMATION SUMMARY ==========")

#     for table_name, df in transformed_data.items():

#         print(
#             f"{table_name}: {len(df)} records transformed"
#         )

#     print("\n========== DATA QUALITY SUMMARY ==========")

#     for table_name, df in transformed_data.items():

#         print(f"\n{table_name}")

#         print(df.isnull().sum())


# if __name__ == "__main__":
#     main()


# from src.extract import extract_data
# from src.transform import transform_data, handle_order_quality


# def main():

#     # Extract
#     data = extract_data()

#     # Transform
#     transformed_data = transform_data(data)

#     # Handle order quality
#     valid_orders, rejected_orders = handle_order_quality(
#         transformed_data["orders"]
#     )

#     print("\n========== ORDER QUALITY SUMMARY ==========")

#     print(f"Original orders: {len(transformed_data['orders'])}")
#     print(f"Valid orders: {len(valid_orders)}")
#     print(f"Rejected orders: {len(rejected_orders)}")

#     print("\nRejection reasons:")
#     print(rejected_orders["rejection_reason"].value_counts())

#     print("\nRejected order samples:")
#     print(rejected_orders.head(10))

#     print("\nRecord count verification:")
#     print(
#         f"Total: {len(valid_orders) + len(rejected_orders)}"
#     )


# if __name__ == "__main__":
#     main()


# from src.extract import extract_data
# from src.transform import transform_data, handle_order_quality
# from src.storage import save_processed_data, save_rejected_data


# def main():

#     # Step 1: Extract
#     data = extract_data()

#     # Step 2: Transform
#     transformed_data = transform_data(data)

#     # Step 3: Handle order quality
#     valid_orders, rejected_orders = handle_order_quality(
#         transformed_data["orders"]
#     )

#     transformed_data["orders"] = valid_orders

#     rejected_data = {
#         "orders": rejected_orders
#     }

#     # Step 4: Save processed datasets
#     print("\n========== SAVING PROCESSED DATA ==========")

#     save_processed_data(transformed_data)

#     # Step 5: Save rejected datasets
#     print("\n========== SAVING REJECTED DATA ==========")

#     save_rejected_data(rejected_data)


# if __name__ == "__main__":
#     main()


# from src.database import test_database_connection


# def main():

#     test_database_connection()


# if __name__ == "__main__":
#     main()



# from src.database import create_tables


# def main():

#     create_tables()


# if __name__ == "__main__":
#     main()



from src.extract import extract_data
from src.transform import transform_data, handle_order_quality
from src.storage import save_processed_data, save_rejected_data
from src.load import load_data


def main():

    print("\n========== STARTING E-COMMERCE ETL PIPELINE ==========\n")

    # STEP 1: EXTRACT
    print("========== EXTRACTING DATA ==========")

    extracted_data = extract_data()

    # STEP 2: TRANSFORM
    print("\n========== TRANSFORMING DATA ==========")

    transformed_data = transform_data(extracted_data)

    # STEP 3: VALIDATE ORDERS
    print("\n========== VALIDATING ORDERS ==========")

    valid_orders, rejected_orders = handle_order_quality(
        transformed_data["orders"]
    )

    transformed_data["orders"] = valid_orders

    print(f"Original orders: {len(extracted_data['orders'])}")
    print(f"Valid orders: {len(valid_orders)}")
    print(f"Rejected orders: {len(rejected_orders)}")

    # STEP 4: VALIDATE PAYMENTS
    print("\n========== VALIDATING PAYMENTS ==========")

    valid_order_ids = set(valid_orders["id"])

    payments_df = transformed_data["payments"]

    valid_payment_mask = payments_df["order_id"].isin(
        valid_order_ids
    )

    valid_payments = payments_df.loc[
        valid_payment_mask
    ].copy()

    rejected_payments = payments_df.loc[
        ~valid_payment_mask
    ].copy()

    rejected_payments["rejection_reason"] = (
        "Referenced order does not exist in valid orders"
    )

    transformed_data["payments"] = valid_payments

    print(f"Original payments: {len(payments_df)}")
    print(f"Valid payments: {len(valid_payments)}")
    print(f"Rejected payments: {len(rejected_payments)}")

    # STEP 5: SAVE PROCESSED DATA
    print("\n========== SAVING PROCESSED DATA ==========")

    save_processed_data(transformed_data)

    # STEP 6: SAVE REJECTED DATA
    print("\n========== SAVING REJECTED DATA ==========")

    rejected_data = {
        "orders": rejected_orders,
        "payments": rejected_payments
    }

    save_rejected_data(rejected_data)

    # STEP 7: LOAD DATA INTO MYSQL
    print("\n========== LOADING DATA INTO MYSQL ==========")

    load_data()

    print("\n========== ETL PIPELINE COMPLETED SUCCESSFULLY ==========")


if __name__ == "__main__":
    main()
