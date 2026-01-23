products_table = """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    count INTEGER NOT NULL,
    completed INTEGER DEFAULT 0
);
"""

insert_products = """
    INSERT INTO products (name, count)
    VALUES (?, ?)
""" 

select_all = "SELECT id, name, count, completed FROM products"

select_completed = """
SELECT id, name, count, completed
FROM products
WHERE completed = 1
"""

select_uncompleted = """
SELECT id, name, count, completed
FROM products
WHERE completed = 0
"""

update_completed = """
UPDATE products
SET completed = ?
WHERE id = ?
"""

delete_product = "DELETE FROM products WHERE id = ?"
