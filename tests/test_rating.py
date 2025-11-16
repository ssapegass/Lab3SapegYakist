import unittest
from src.bookstore.inventory import Inventory, Book

class TestBookRating(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення інвентаря для тестів рейтингу")
        self.inventory = Inventory()
        self.book = Book(
            title="Мистецтво війни",
            author="Сунь-цзи",
            isbn="9781234567897",
            price=200,
            quantity=5
        )
        self.inventory.add_book(self.book)

    def test_add_rating_success(self):
        print("[TEST] Додавання коректної оцінки")
        self.inventory.add_rating("9781234567897", 5)
        self.inventory.add_rating("9781234567897", 3)

        average = self.inventory.get_average_rating("9781234567897")
        self.assertEqual(average, 4.0)
        print(f"[OK] Середній рейтинг розраховано: {average}")

    def test_add_rating_invalid(self):
        print("[TEST] Додавання некоректної оцінки")
        with self.assertRaises(ValueError):
            self.inventory.add_rating("9781234567897", 6)

        with self.assertRaises(ValueError):
            self.inventory.add_rating("9781234567897", 0)

        print("[OK] Некоректні оцінки коректно оброблені")

if __name__ == "__main__":
    unittest.main()
