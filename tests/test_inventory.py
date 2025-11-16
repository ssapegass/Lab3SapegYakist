import unittest
from src.bookstore.inventory import Inventory, Book

class TestInventory(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення нового інвентаря")
        self.inventory = Inventory()

    def test_add_book_success(self):
        print("[TEST] Тест успішного додавання книги")

        book = Book(
            title="Мистецтво війни",
            author="Сунь-цзи",
            isbn="9781234567897",
            price=200,
            quantity=5
        )

        self.inventory.add_book(book)

        # Перевіряємо, що книга додана
        self.assertIn("9781234567897", self.inventory.books)
        print("[OK] Книга успішно додана до інвентарю")

    def test_add_book_duplicate_isbn(self):
        print("[TEST] Тест додавання книги з дубльованим ISBN")

        book1 = Book(
            title="Мистецтво війни",
            author="Сунь-цзи",
            isbn="1111",
            price=200,
            quantity=5
        )

        book2 = Book(
            title="Інша книга",
            author="Автор",
            isbn="1111",
            price=150,
            quantity=3
        )

        self.inventory.add_book(book1)

        # Очікуємо помилку
        with self.assertRaises(ValueError):
            self.inventory.add_book(book2)

        print("[OK] Помилка дубльованого ISBN коректно оброблена")

if __name__ == "__main__":
    unittest.main()
