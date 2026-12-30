import pandas as pd
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent
raw_data_dir = base_dir / "data" / "raw"


def extract_data():
    datasets = {
        "categories": "categories.csv",
        "customers": "customers.csv",
        "orders": "orders.csv",
        "payments": "payments.csv",
        "products": "products.csv"
    }
    extracted_data = {}
    for table_name, file_name in datasets.items():
        file_path = raw_data_dir / file_name
        if not file_path.exists():
            raise FileNotFoundError(f"file not found {file_path}")
        df = pd.read_csv(file_path)
        extracted_data[table_name] = df
        print(f"{table_name}: {len(df)} records extracted")
    return extracted_data

