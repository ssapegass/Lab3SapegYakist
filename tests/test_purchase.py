import unittest
from src.bookstore.inventory import Inventory, Book

class TestPurchase(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення інвентаря для тестів покупки")
        self.inventory = Inventory()

        # Додаємо книгу в інвентар для тестів
        self.book = Book(
            title="Мистецтво війни",
            author="Сунь-цзи",
            isbn="9781234567897",
            price=200,
            quantity=5
        )
        self.inventory.add_book(self.book)

    def test_purchase_success(self):
        print("[TEST] Покупка книги — успішно")

        # Покупка 3 екземплярів
        self.inventory.purchase_book(isbn="9781234567897", quantity=3)

        # Перевірка залишку
        remaining = self.inventory.books["9781234567897"].quantity
        self.assertEqual(remaining, 2)
        print(f"[OK] Кількість після покупки: {remaining}")

    def test_purchase_insufficient_quantity(self):
        print("[TEST] Покупка книги — недостатньо примірників")

        # Спроба купити більше, ніж є
        with self.assertRaises(ValueError):
            self.inventory.purchase_book(isbn="9781234567897", quantity=10)

        print("[OK] Помилка недостатньої кількості коректно оброблена")

    def test_purchase_nonexistent_book(self):
        print("[TEST] Покупка книги — ISBN не існує")

        with self.assertRaises(ValueError):
            self.inventory.purchase_book(isbn="0000", quantity=1)

        print("[OK] Помилка покупки неіснуючої книги коректно оброблена")

if __name__ == "__main__":
    unittest.main()
