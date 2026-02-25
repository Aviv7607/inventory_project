"""
models/product.py
-----------------
מחלקת המודל של מוצר - מייצגת ישות אחת במלאי.
"""


class Product:
    """
    מייצגת מוצר בודד במלאי.

    תכונות:
        product_id (int): מזהה ייחודי
        name (str): שם המוצר
        category (str): קטגוריה
        price (float): מחיר
        quantity (int): כמות במלאי
    """

    def __init__(self, name: str, category: str, price: float, quantity: int, product_id: int = None):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    # --- Dunder methods ---

    def __repr__(self) -> str:
        """ייצוג טכני של האובייקט (שימושי ל-debugging)."""
        return (f"Product(id={self.product_id}, name='{self.name}', "
                f"category='{self.category}', price={self.price}, qty={self.quantity})")

    def __str__(self) -> str:
        """ייצוג קריא למשתמש."""
        return f"[{self.product_id}] {self.name} | {self.category} | ₪{self.price:.2f} | מלאי: {self.quantity}"

    def __add__(self, other: "Product") -> float:
        """
        Operator Overloading: + בין שני מוצרים מחשב את שווי המלאי הכולל שלהם.
        דוגמה: total_value = product_a + product_b
        """
        return self.total_value() + other.total_value()

    def __eq__(self, other: "Product") -> bool:
        """השוואת שני מוצרים לפי ID."""
        if not isinstance(other, Product):
            return NotImplemented
        return self.product_id == other.product_id

    # --- Business logic ---

    def total_value(self) -> float:
        """מחזיר את שווי המלאי של מוצר זה (מחיר × כמות)."""
        return self.price * self.quantity

    def is_low_stock(self, threshold: int = 5) -> bool:
        """מחזיר True אם הכמות נמוכה מהסף."""
        return self.quantity < threshold

    def to_dict(self) -> dict:
        """ממיר את המוצר למילון (שימושי לשמירה ב-DB)."""
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
        }

    @classmethod
    def from_row(cls, row: tuple) -> "Product":
        """
        Class method: יוצר אובייקט Product מ-tuple שמגיע מה-DB.
        row = (product_id, name, category, price, quantity)
        """
        product_id, name, category, price, quantity = row
        return cls(name=name, category=category, price=price,
                   quantity=quantity, product_id=product_id)
