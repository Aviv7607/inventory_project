"""
database/db_handler.py
-----------------------
שכבת הנתונים (Model ב-MVC): אחראית על כל פעולות ה-SQLite.
מכיל מחלקה אחת בלבד - DatabaseHandler - עם SoC (Separation of Concerns) מלא.
"""

import sqlite3
from models.product import Product


class DatabaseHandler:
    """
    מטפל בחיבור ובפעולות מול מסד הנתונים SQLite.

    כל מופע (instance) מחזיק חיבור פתוח לקובץ ה-DB.
    """

    def __init__(self, db_path: str = "inventory.db"):
        self.db_path = db_path
        self._connection = sqlite3.connect(self.db_path)
        self._create_table()

    def _create_table(self) -> None:
        """יוצר את הטבלה אם לא קיימת (private method)."""
        query = """
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT    NOT NULL,
                category   TEXT    NOT NULL,
                price      REAL    NOT NULL CHECK(price >= 0),
                quantity   INTEGER NOT NULL CHECK(quantity >= 0)
            );
        """
        self._connection.execute(query)
        self._connection.commit()

    # --- CRUD ---

    def add_product(self, product: Product) -> int:
        """מוסיף מוצר חדש ל-DB. מחזיר את ה-ID שנוצר."""
        query = """
            INSERT INTO products (name, category, price, quantity)
            VALUES (?, ?, ?, ?)
        """
        cursor = self._connection.execute(
            query, (product.name, product.category, product.price, product.quantity)
        )
        self._connection.commit()
        return cursor.lastrowid

    def get_all_products(self) -> list[Product]:
        """מחזיר את כל המוצרים ברשימה."""
        cursor = self._connection.execute(
            "SELECT product_id, name, category, price, quantity FROM products ORDER BY product_id"
        )
        return [Product.from_row(row) for row in cursor.fetchall()]

    def get_product_by_id(self, product_id: int) -> Product | None:
        """מחזיר מוצר לפי ID, או None אם לא קיים."""
        cursor = self._connection.execute(
            "SELECT product_id, name, category, price, quantity FROM products WHERE product_id = ?",
            (product_id,)
        )
        row = cursor.fetchone()
        return Product.from_row(row) if row else None

    def search_by_name(self, keyword: str) -> list[Product]:
        """חיפוש מוצרים לפי שם (חלקי)."""
        cursor = self._connection.execute(
            "SELECT product_id, name, category, price, quantity FROM products WHERE name LIKE ?",
            (f"%{keyword}%",)
        )
        return [Product.from_row(row) for row in cursor.fetchall()]

    def update_product(self, product: Product) -> bool:
        """מעדכן מוצר קיים. מחזיר True אם הצליח."""
        query = """
            UPDATE products
            SET name=?, category=?, price=?, quantity=?
            WHERE product_id=?
        """
        cursor = self._connection.execute(
            query,
            (product.name, product.category, product.price,
             product.quantity, product.product_id)
        )
        self._connection.commit()
        return cursor.rowcount > 0

    def delete_product(self, product_id: int) -> bool:
        """מוחק מוצר לפי ID. מחזיר True אם הצליח."""
        cursor = self._connection.execute(
            "DELETE FROM products WHERE product_id = ?", (product_id,)
        )
        self._connection.commit()
        return cursor.rowcount > 0

    def close(self) -> None:
        """סוגר את חיבור ה-DB."""
        self._connection.close()
