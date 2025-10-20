import psycopg2  # PostgreSQL database adapter
import pandas as pd
import os
from config.db_config import DB_CONFIG


def load_to_postgres(csv_path):
    # Connect to PostgreSQL database
    conn = psycopg2.connect(**DB_CONFIG)

    cursor = conn.cursor()  # Cursor acts like a handle to execute SQL commands within the database connection
    print("Connected to the database successfully")

    # Create table statement
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS weather_data
                   (
                       timestamp
                       TIMESTAMP,
                       temperature
                       FLOAT,
                       humidity
                       FLOAT
                   )""")
    conn.commit()  # Make the change permanent in database
    print("Table created or already exists")

    # Read CSV file into a dataframe

    df = pd.read_csv(csv_path)
    # Insert each row into Postgres
    for _, row in df.iterrows():
        cursor.execute(
            "INSERT INTO weather_data (timestamp, temperature, humidity) VALUES (%s, %s, %s)",
            (row["timestamp"], row["temperature"], row["humidity"])
        )
    conn.commit()
    print("Data loaded into the database successfully")
    cursor.close()
    conn.close()


if __name__ == "__main__":
    csv_path = os.path.expanduser(
        f"~/airflow_projects/destination/cleaned_weather_20251016_2216.csv")  # Example cleaned file path
    print("Loading data to PostgreSQL...")
    load_to_postgres(csv_path)
