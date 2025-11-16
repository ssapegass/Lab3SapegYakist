import unittest
from src.bookstore.inventory import Inventory, Book

class TestBookSearch(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення інвентаря для тестів пошуку")
        self.inventory = Inventory()

        self.book1 = Book(title="Мистецтво війни", author="Сунь-цзи", isbn="1111", price=200, quantity=5, genre="Філософія")
        self.book2 = Book(title="Війна і мир", author="Толстой", isbn="2222", price=300, quantity=3, genre="Роман")
        self.book3 = Book(title="Мистецтво любові", author="Овідій", isbn="3333", price=150, quantity=4, genre="Філософія")

        self.inventory.add_book(self.book1)
        self.inventory.add_book(self.book2)
        self.inventory.add_book(self.book3)

    def test_search_by_title(self):
        print("[TEST] Пошук за назвою")
        results = self.inventory.search_books(title="Мистецтво")
        self.assertEqual(len(results), 2)
        print(f"[OK] Знайдено {len(results)} книги за назвою 'Мистецтво'")

    def test_search_by_author(self):
        print("[TEST] Пошук за автором")
        results = self.inventory.search_books(author="Толстой")
        self.assertEqual(len(results), 1)
        print(f"[OK] Знайдено {len(results)} книгу автора 'Толстой'")

    def test_search_by_genre(self):
        print("[TEST] Пошук за жанром")
        results = self.inventory.search_books(genre="Філософія")
        self.assertEqual(len(results), 2)
        print(f"[OK] Знайдено {len(results)} книги жанру 'Філософія'")

    def test_search_multiple_criteria(self):
        print("[TEST] Пошук за автором і жанром")
        results = self.inventory.search_books(author="Овідій", genre="Філософія")
        self.assertEqual(len(results), 1)
        print(f"[OK] Знайдено {len(results)} книгу за автором 'Овідій' і жанром 'Філософія'")

    def test_search_no_results(self):
        print("[TEST] Пошук без результатів")
        results = self.inventory.search_books(title="Невідома книга")
        self.assertEqual(len(results), 0)
        print(f"[OK] Збігів не знайдено, результат порожній")

if __name__ == "__main__":
    unittest.main()
