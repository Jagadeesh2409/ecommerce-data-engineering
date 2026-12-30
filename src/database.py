import os
from src.models import Base
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text


load_dotenv()


def get_database_engine():

    database_url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(
        database_url,
        pool_pre_ping=True,
        pool_recycle=1800
    )

    return engine


def test_database_connection():

    engine = get_database_engine()

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT 1")
            )

            print("Database connection successful!")
            print(f"Test query result: {result.scalar()}")

    finally:
        engine.dispose()

def create_tables():

    engine = get_database_engine()

    try:
        Base.metadata.create_all(engine)

        print("Database tables created successfully!")

    finally:
        engine.dispose()