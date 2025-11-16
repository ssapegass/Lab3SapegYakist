import unittest
from src.bookstore.inventory import Inventory, Book

class TestDiscount(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення інвентаря для тестів знижок")
        self.inventory = Inventory()
        self.book1 = Book(title="Мистецтво війни", author="Сунь-цзи", isbn="1111", price=200, quantity=5, genre="Філософія")
        self.book2 = Book(title="Війна і мир", author="Толстой", isbn="2222", price=300, quantity=3, genre="Роман")
        self.inventory.add_book(self.book1)
        self.inventory.add_book(self.book2)

    def test_apply_discount_to_book(self):
        print("[TEST] Застосування знижки до книги")
        self.inventory.set_discount(isbn="1111", percent=10)  # 10% знижка

        final_price = self.inventory.get_price("1111")
        self.assertEqual(final_price, 180)  # 200 - 10%
        print(f"[OK] Фінальна ціна після знижки: {final_price}")

    def test_apply_discount_to_genre(self):
        print("[TEST] Застосування знижки до жанру")
        self.inventory.set_discount(genre="Роман", percent=20)  # 20% знижка

        final_price = self.inventory.get_price("2222")
        self.assertEqual(final_price, 240)  # 300 - 20%
        print(f"[OK] Фінальна ціна після знижки: {final_price}")

    def test_discount_overrides_previous(self):
        print("[TEST] Перезапис знижки на книгу")
        self.inventory.set_discount(isbn="1111", percent=10)
        self.inventory.set_discount(isbn="1111", percent=30)  # нова знижка

        final_price = self.inventory.get_price("1111")
        self.assertEqual(final_price, 140)  # 200 - 30%
        print(f"[OK] Фінальна ціна після нової знижки: {final_price}")

if __name__ == "__main__":
    unittest.main()
