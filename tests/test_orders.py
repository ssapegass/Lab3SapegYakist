import unittest
from src.bookstore.inventory import Inventory, Book
from src.bookstore.orders import Order, Customer

class TestOrders(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення інвентаря та замовлень для тестів")
        self.inventory = Inventory()
        self.customer = Customer(name="Іван", contact="ivan@example.com")

        # Додаємо книгу в інвентар
        self.book = Book(
            title="Мистецтво війни",
            author="Сунь-цзи",
            isbn="9781234567897",
            price=200,
            quantity=5
        )
        self.inventory.add_book(self.book)

    def test_create_order_success(self):
        print("[TEST] Створення замовлення — успішно")

        order = Order(customer=self.customer)
        order.add_book(self.inventory, isbn="9781234567897", quantity=2)

        # Перевіряємо кількість в замовленні
        self.assertEqual(order.books["9781234567897"]["quantity"], 2)

        # Перевіряємо загальну вартість
        self.assertEqual(order.total_price, 400)

        # Перевіряємо, що інвентар оновився
        self.assertEqual(self.inventory.books["9781234567897"].quantity, 3)

        print(f"[OK] Замовлення створено. Загальна сума: {order.total_price}")

    def test_order_status_tracking(self):
        print("[TEST] Відстеження статусу замовлення")

        order = Order(customer=self.customer)
        order.add_book(self.inventory, isbn="9781234567897", quantity=1)

        order.update_status("відправлено")
        self.assertEqual(order.status, "відправлено")

        order.update_status("доставлено")
        self.assertEqual(order.status, "доставлено")

        print(f"[OK] Статус замовлення оновлено до: {order.status}")

if __name__ == "__main__":
    unittest.main()
