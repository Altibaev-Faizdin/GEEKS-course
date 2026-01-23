from config import path_db
from db import queries
import sqlite3


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.products_table)
    conn.commit()
    conn.close()

def add_product(name, count):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_products, (name, count))
    conn.commit()
    conn.close()


def get_products(filter_type="all"):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    
    if filter_type == "all":
        cursor.execute(queries.select_all)
    elif filter_type == "completed":
        cursor.execute(queries.select_completed)
    else:
        cursor.execute(queries.select_uncompleted)

    data = cursor.fetchall()
    conn.close()
    return data

def set_completed(product_id, value):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_completed, (value, product_id))
    conn.commit()
    conn.close()


def delete_product(product_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_product, (product_id,))
    conn.commit()
    conn.close()

