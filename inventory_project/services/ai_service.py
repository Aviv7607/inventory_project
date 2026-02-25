"""
services/ai_service.py
-----------------------
חיבור לשרת Ollama המקומי.
שולח בקשות HTTP ומקבל תשובות מהמודל.
"""

import requests


class AIService:

    BASE_URL = "http://localhost:11434/api/generate"
    MODEL = "llama3.2"

    def _ask(self, prompt: str) -> str:
        """שולח prompt לשרת ומחזיר את התשובה. (private)"""
        try:
            response = requests.post(
                self.BASE_URL,
                json={"model": self.MODEL, "prompt": prompt, "stream": False},
                timeout=60
            )
            return response.json().get("response", "").strip()
        except requests.ConnectionError:
            return "שגיאה: שרת Ollama לא פעיל. האם הרצת docker compose up?"
        except Exception as e:
            return f"שגיאה: {e}"

    def classify_product(self, product_name: str) -> str:
        """מבקש מה-AI לסווג מוצר לקטגוריה."""
        prompt = (
            f"You are a product categorization assistant. "
            f"Given the product name '{product_name}', reply with ONE category word only. "
            f"Examples: Electronics, Food, Clothing, Stationery, Tools. "
            f"Reply with the category word only, nothing else."
            f"Reply in English only."
        )
        return self._ask(prompt)

    def answer_question(self, question: str, products_summary: str) -> str:
        """עונה על שאלה חופשית לגבי המלאי."""
        prompt = (
            f"You are an inventory assistant. Here is the current inventory:\n"
            f"{products_summary}\n\n"
            f"Answer this question in English: {question}"
        )
        return self._ask(prompt)
