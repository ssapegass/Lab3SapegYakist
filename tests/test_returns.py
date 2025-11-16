import unittest
from src.bookstore.inventory import Inventory, Book
from src.bookstore.orders import Order, Customer

class TestReturns(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення інвентаря та замовлення для тестів повернень")
        self.inventory = Inventory()
        self.customer = Customer(name="Іван", contact="ivan@example.com")

        self.book = Book(title="Мистецтво війни", author="Сунь-цзи", isbn="1111", price=200, quantity=5)
        self.inventory.add_book(self.book)

        self.order = Order(customer=self.customer)
        self.order.add_book(self.inventory, isbn="1111", quantity=3)  # замовлено 3 книги

    def test_return_book_success(self):
        print("[TEST] Повернення книги — успішно")
        self.order.return_book(self.inventory, isbn="1111", quantity=2)

        # Перевірка кількості у замовленні та інвентарі
        self.assertEqual(self.order.books["1111"]["quantity"], 1)
        self.assertEqual(self.inventory.books["1111"].quantity, 4)  # 5 -3 +2
        self.assertEqual(self.order.total_price, 200)  # 200 * 1 залишилось
        print(f"[OK] Повернення оброблено, залишок у замовленні: {self.order.books['1111']['quantity']}")

    def test_return_book_too_many(self):
        print("[TEST] Повернення більше, ніж куплено")
        with self.assertRaises(ValueError):
            self.order.return_book(self.inventory, isbn="1111", quantity=5)
        print("[OK] Помилка при поверненні забагато екземплярів коректно оброблена")

if __name__ == "__main__":
    unittest.main()
