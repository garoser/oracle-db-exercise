# Connect to the EIS Oracle database using credentials from the .env file.
# Run a query against the CONFIG table to retrieve the configuration settings for the application.

import logging
import os
import sys

import oracledb
from dotenv import load_dotenv

load_dotenv()


def configure_logging(log_file=None):
    if log_file:
        handler = logging.FileHandler(log_file)
    else:
        handler = logging.StreamHandler()

    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    root_logger = logging.getLogger()
    root_logger.handlers = []
    root_logger.addHandler(handler)
    root_logger.setLevel(logging.ERROR)
    return root_logger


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
    log_file = sys.argv[1] if len(sys.argv) > 1 else None
    configure_logging(log_file)

    try:
        rows = run_query("SELECT * FROM CONFIG")
    except Exception as exc:
        logging.error("Query failed: %s", exc)
        raise

    for row in rows:
        print(row)