
import pandas as pd
from pathlib import Path

from src.database import get_database_engine


BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def load_data():

    engine = get_database_engine()

    load_order = [
        "categories",
        "customers",
        "products",
        "orders",
        "payments"
    ]

    delete_order = [
        "payments",
        "orders",
        "products",
        "customers",
        "categories"
    ]

    try:
        with engine.begin() as connection:

            # Step 1: Delete existing records
            for table_name in delete_order:
                connection.exec_driver_sql(
                    f"DELETE FROM `{table_name}`"
                )

            # Step 2: Insert processed records
            for table_name in load_order:

                file_path = PROCESSED_DIR / f"{table_name}.csv"

                if not file_path.exists():
                    raise FileNotFoundError(
                        f"Processed file not found: {file_path}"
                    )

                df = pd.read_csv(file_path)

                df.to_sql(
                    name=table_name,
                    con=connection,
                    if_exists="append",
                    index=False,
                    chunksize=500
                )

                print(
                    f"{table_name}: {len(df)} records loaded"
                )

        print("All data loaded successfully!")

    finally:
        engine.dispose()
