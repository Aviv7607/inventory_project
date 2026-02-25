from models.product import Product


class CliView:

    MENU = """
+--------------------------------------+
|   Inventory Management System        |
+--------------------------------------+
|  1. Show all products                |
|  2. Add new product                  |
|  3. Search product by name           |
|  4. Update product                   |
|  5. Delete product                   |
|  6. Inventory statistics             |
|  7. AI - classify product            |
|  8. AI - ask about inventory         |
|  0. Exit                             |
+--------------------------------------+
Choose option: """

    @staticmethod
    def show_menu() -> str:
        return input(CliView.MENU).strip()

    @staticmethod
    def show_products(products: list[Product]) -> None:
        if not products:
            print("\nNo products found.\n")
            return

        print()
        print(f"{'ID':<5}{'Name':<16}{'Category':<14}{'Price':>9}{'Qty':>6}{'Total':>11}")
        print("-" * 63)
        for p in products:
            warning = " (!)" if p.is_low_stock() else ""
            print(f"{p.product_id:<5}{p.name:<16}{p.category:<14}"
                  f"${p.price:>8.2f}{p.quantity:>6}{p.total_value():>11.2f}{warning}")
        print("-" * 63)
        print(f"Total products: {len(products)}\n")

    @staticmethod
    def show_message(msg: str) -> None:
        print(f"\n{msg}\n")

    @staticmethod
    def show_error(msg: str) -> None:
        print(f"\nError: {msg}\n")

    @staticmethod
    def show_stats(products: list[Product]) -> None:
        if not products:
            print("\nNo data available.\n")
            return
        total_value = sum(p.total_value() for p in products)
        total_items = sum(p.quantity for p in products)
        low_stock = [p for p in products if p.is_low_stock()]
        most_valuable = max(products, key=lambda p: p.total_value())

        print("\nInventory Statistics:")
        print("-" * 40)
        print(f"  Product types:    {len(products)}")
        print(f"  Total items:      {total_items}")
        print(f"  Total value:      ${total_value:,.2f}")
        print(f"  Most valuable:    {most_valuable.name} (${most_valuable.total_value():,.2f})")
        if low_stock:
            names = ", ".join(p.name for p in low_stock)
            print(f"  Low stock (<5):   {names}")
        print()

    @staticmethod
    def get_product_input() -> dict | None:
        print("\n--- Add New Product (press Enter to cancel) ---")
        try:
            name = input("  Name: ").strip()
            if not name:
                return None
            category = input("  Category: ").strip()
            if not category:
                return None
            price = float(input("  Price: ").strip())
            if price < 0:
                raise ValueError("Price cannot be negative")
            quantity = int(input("  Quantity: ").strip())
            if quantity < 0:
                raise ValueError("Quantity cannot be negative")
            return {"name": name, "category": category, "price": price, "quantity": quantity}
        except ValueError as e:
            print(f"\nInvalid input: {e}\n")
            return None

    @staticmethod
    def get_id_input(prompt: str = "  Enter ID: ") -> int | None:
        try:
            val = input(prompt).strip()
            return int(val) if val else None
        except ValueError:
            return None

    @staticmethod
    def get_search_keyword() -> str:
        return input("\n  Enter search term: ").strip()

    @staticmethod
    def get_update_input(product: Product) -> dict | None:
        print(f"\n--- Update: {product.name} (Enter to keep current value) ---")
        try:
            name = input(f"  Name [{product.name}]: ").strip() or product.name
            category = input(f"  Category [{product.category}]: ").strip() or product.category
            price_input = input(f"  Price [${product.price}]: ").strip()
            price = float(price_input) if price_input else product.price
            qty_input = input(f"  Quantity [{product.quantity}]: ").strip()
            quantity = int(qty_input) if qty_input else product.quantity
            return {"name": name, "category": category, "price": price, "quantity": quantity}
        except ValueError:
            print("\nInvalid input\n")
            return None

    @staticmethod
    def confirm(prompt: str = "  Are you sure? (y/n): ") -> bool:
        return input(prompt).strip().lower() == 'y'
