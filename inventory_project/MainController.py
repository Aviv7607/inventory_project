from models.product import Product
from database.db_handler import DatabaseHandler
from views.cli_view import CliView
from services.ai_service import AIService


class MainController:

    def __init__(self):
        self._db = DatabaseHandler()
        self._view = CliView()
        self._ai = AIService()
        self._running = False

    def run(self) -> None:
        self._running = True
        self._view.show_message("Welcome to the Inventory Management System!")
        while self._running:
            choice = self._view.show_menu()
            self._dispatch(choice)
        self._db.close()
        self._view.show_message("Goodbye!")

    def _dispatch(self, choice: str) -> None:
        actions = {
            "1": self._show_all,
            "2": self._add_product,
            "3": self._search,
            "4": self._update_product,
            "5": self._delete_product,
            "6": self._show_stats,
            "7": self._ai_classify,
            "8": self._ai_question,
            "0": self._exit,
        }
        action = actions.get(choice)
        if action:
            action()
        else:
            self._view.show_error("Invalid choice. Please enter a number between 0 and 8.")

    def _show_all(self) -> None:
        products = self._db.get_all_products()
        self._view.show_products(products)

    def _add_product(self) -> None:
        data = self._view.get_product_input()
        if data is None:
            self._view.show_message("Operation cancelled.")
            return
        new_product = Product(**data)
        product_id = self._db.add_product(new_product)
        self._view.show_message(f"Product '{new_product.name}' added! (ID: {product_id})")

    def _search(self) -> None:
        keyword = self._view.get_search_keyword()
        if not keyword:
            return
        results = self._db.search_by_name(keyword)
        if results:
            self._view.show_message(f"Found {len(results)} result(s):")
            self._view.show_products(results)
        else:
            self._view.show_message(f"No products found matching '{keyword}'.")

    def _update_product(self) -> None:
        product_id = self._view.get_id_input("  Enter product ID to update: ")
        if product_id is None:
            self._view.show_error("Invalid ID.")
            return
        product = self._db.get_product_by_id(product_id)
        if product is None:
            self._view.show_error(f"Product with ID {product_id} not found.")
            return
        data = self._view.get_update_input(product)
        if data is None:
            self._view.show_message("Operation cancelled.")
            return
        product.name = data["name"]
        product.category = data["category"]
        product.price = data["price"]
        product.quantity = data["quantity"]
        if self._db.update_product(product):
            self._view.show_message(f"Product '{product.name}' updated successfully!")
        else:
            self._view.show_error("Update failed.")

    def _delete_product(self) -> None:
        product_id = self._view.get_id_input("  Enter product ID to delete: ")
        if product_id is None:
            self._view.show_error("Invalid ID.")
            return
        product = self._db.get_product_by_id(product_id)
        if product is None:
            self._view.show_error(f"Product with ID {product_id} not found.")
            return
        self._view.show_message(f"About to delete: {product}")
        if self._view.confirm():
            if self._db.delete_product(product_id):
                self._view.show_message(f"Product '{product.name}' deleted.")
            else:
                self._view.show_error("Delete failed.")
        else:
            self._view.show_message("Delete cancelled.")

    def _show_stats(self) -> None:
        products = self._db.get_all_products()
        self._view.show_stats(products)

    def _ai_classify(self) -> None:
        product_id = self._view.get_id_input("  Enter product ID to classify: ")
        if product_id is None:
            return
        product = self._db.get_product_by_id(product_id)
        if product is None:
            self._view.show_error(f"Product {product_id} not found.")
            return

        self._view.show_message("Waiting for AI...")
        suggested = self._ai.classify_product(product.name)
        self._view.show_message(f"AI suggests category: '{suggested}' (current: '{product.category}')")

        confirm = input("  Apply suggested category? (y/n): ").strip().lower()
        if confirm == 'y':
            product.category = suggested
            if self._db.update_product(product):
                self._view.show_message(f"Category updated to '{suggested}'!")
            else:
                self._view.show_error("Update failed.")
        else:
            self._view.show_message("Category unchanged.")

    def _ai_question(self) -> None:
        question = input("\n  Ask a question about the inventory: ").strip()
        if not question:
            return
        products = self._db.get_all_products()
        summary = "\n".join(str(p) for p in products)
        self._view.show_message("Waiting for AI...")
        result = self._ai.answer_question(question, summary)
        self._view.show_message(f"AI answer:\n{result}")

    def _exit(self) -> None:
        self._running = False


if __name__ == "__main__":
    controller = MainController()
    controller.run()
