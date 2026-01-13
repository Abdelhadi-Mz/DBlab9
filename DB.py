import os
import mysql.connector
from mysql.connector import pooling

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "VotreMdp")          # changé (au lieu de password direct partout)
DB_NAME = os.getenv("DB_NAME", "universite_dev")    # changé (universite -> universite_dev)

POOL_NAME = os.getenv("DB_POOL_NAME", "uni_pool")   # changé (app_pool -> uni_pool)
POOL_SIZE = int(os.getenv("DB_POOL_SIZE", "5"))

cnx_pool = pooling.MySQLConnectionPool(
    pool_name=POOL_NAME,
    pool_size=POOL_SIZE,
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASS,
    database=DB_NAME,
    autocommit=False
)

def get_connection():
    """Return one pooled MySQL connection."""
    return cnx_pool.get_connection()


if __name__ == "__main__":
    c = get_connection()
    print("Connected:", c.is_connected())
    c.close()


this is an updated version!