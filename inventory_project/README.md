# 🏪 מערכת ניהול מלאי - פרויקט OOP בפייתון

## מבנה הפרויקט

```
inventory_project/
│
├── MainController.py       ← לולאת REPL + לוגיקת בקרה (Controller)
│
├── models/
│   ├── __init__.py
│   └── product.py          ← מחלקת Product (Model)
│
├── views/
│   ├── __init__.py
│   └── cli_view.py         ← ממשק משתמש CLI (View)
│
├── database/
│   ├── __init__.py
│   └── db_handler.py       ← SQLite CRUD (Data Layer)
│
└── inventory.db            ← נוצר אוטומטית בהרצה ראשונה
```

## הרצה

```bash
python MainController.py
```

---

## הסבר המושגים (נספח א')

### 1. SoC – Separation of Concerns
עקרון לפיו כל מודול / מחלקה אחראית לדבר אחד בלבד.
בפרויקט: `Product` = נתונים, `CliView` = תצוגה, `DatabaseHandler` = DB, `MainController` = לוגיקה.

### 2. מודול (לוגי ופיזי)
- **פיזי**: קובץ `.py` בודד (למשל `product.py`)
- **לוגי**: קבוצת קוד בעלת תפקיד מוגדר (למשל תיקיית `models/`)

### 3. תכונות מודול: צימוד ולכידות
- **לכידות (Cohesion)**: עד כמה הקוד בתוך מודול קשור לנושא אחד → גבוהה = טוב
- **צימוד (Coupling)**: עד כמה מודולים תלויים זה בזה → נמוך = טוב

### 4. מחלקה (Class)
תבנית ליצירת אובייקטים. בפרויקט: `Product`, `CliView`, `DatabaseHandler`, `MainController`.

### 5. אובייקט (Instance)
מופע קונקרטי של מחלקה:
```python
p = Product(name="עט", category="כתיבה", price=5.0, quantity=100)
```

### 6. אנקפסולציה (Encapsulation)
הסתרת פרטי מימוש. בפרויקט: `_db`, `_view`, `_running` (קו תחתון = private convention).
המתודות `_create_table`, `_dispatch` הן פנימיות.

### 7. הורשה (Inheritance)
ירושה אנכית = מחלקה יורשת מאחת. ירושה מרובה = יורשת ממספר מחלקות.
```python
class ElectronicProduct(Product):  # ירושה אנכית
    def __init__(self, warranty_years, **kwargs):
        super().__init__(**kwargs)
        self.warranty_years = warranty_years
```

### 8. פולימורפיזם (Polymorphism)
אובייקטים שונים מגיבים אחרת לאותה פעולה. דוגמה: `__str__` מוגדר אחרת בכל מחלקה.

### 9. פונקציות Dunder (Double UNDERscore)
מתודות מיוחדות של פייתון: `__init__`, `__str__`, `__repr__`, `__add__`, `__eq__`.

### 10. Operator Overloading – `__add__`
```python
# product.py
def __add__(self, other):
    return self.total_value() + other.total_value()

# שימוש:
total = product_a + product_b  # קורא ל-__add__ בצורה שקופה
```

### 11. Operator Overloading – `__repr__`
```python
def __repr__(self):
    return f"Product(id={self.product_id}, name='{self.name}', ...)"
```
`__repr__` = ייצוג טכני (ל-debugging), `__str__` = ייצוג קריא (להצגה).

### 12. MRO – Method Resolution Order
הסדר שבו פייתון מחפש מתודות בעץ ירושה (C3 Linearization).
```python
Product.__mro__  # → (<class 'Product'>, <class 'object'>)
```

### 13. תבנית MVC
| שכבה | קובץ | אחריות |
|------|------|--------|
| Model | `models/product.py` + `database/db_handler.py` | נתונים ולוגיקה עסקית |
| View | `views/cli_view.py` | הצגה וקלט בלבד |
| Controller | `MainController.py` | ניתוב + REPL |
