import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "pet_adoption.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    pass
