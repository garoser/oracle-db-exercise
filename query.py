# Connect to the EIS Oracle database using credentials from the .env file.
# Run a query against the CONFIG table to retrieve the configuration settings for the application.

import os
import oracledb
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    username = os.getenv("DB_USERNAME")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT", "1521")
    service_name = os.getenv("DB_SERVICE_NAME")

    if not username or not password or not host or not service_name:
        raise ValueError("Set DB_USERNAME, DB_PASSWORD, DB_HOST, and DB_SERVICE_NAME in your .env file")

    dsn = f"{host}:{port}/{service_name}"
    return oracledb.connect(user=username, password=password, dsn=dsn)


def run_query(query):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()
    finally:
        connection.close()


if __name__ == "__main__":
    rows = run_query("SELECT * FROM CONFIG")
    for row in rows:
        print(row)