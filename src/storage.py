from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DIR = BASE_DIR / "data" / "processed"
REJECTED_DIR = BASE_DIR / "data" / "rejected"


def save_processed_data(data):

    PROCESSED_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for table_name, df in data.items():

        file_path = PROCESSED_DIR / f"{table_name}.csv"

        df.to_csv(
            file_path,
            index=False
        )

        print(
            f"{table_name}: {len(df)} records saved"
        )


def save_rejected_data(data):

    REJECTED_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for table_name, df in data.items():

        if df.empty:
            continue

        file_path = REJECTED_DIR / f"{table_name}_rejected.csv"

        df.to_csv(
            file_path,
            index=False
        )

        print(
            f"{table_name}: {len(df)} rejected records saved"
        )   