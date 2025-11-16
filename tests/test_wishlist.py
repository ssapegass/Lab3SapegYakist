import unittest
from src.bookstore.wishlist import WishlistManager

class TestWishlistManager(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення WishlistManager для тестів")
        self.manager = WishlistManager()
        self.username = "ivan"
        self.isbn1 = "1111"
        self.isbn2 = "2222"

    def test_add_to_wishlist(self):
        print("[TEST] Додавання книги до списку бажань")
        self.manager.add_to_wishlist(self.username, self.isbn1)
        self.assertIn(self.isbn1, self.manager.get_wishlist(self.username))
        print("[OK] Книга додана до списку бажань")

    def test_remove_from_wishlist(self):
        print("[TEST] Видалення книги зі списку бажань")
        self.manager.add_to_wishlist(self.username, self.isbn1)
        self.manager.remove_from_wishlist(self.username, self.isbn1)
        self.assertNotIn(self.isbn1, self.manager.get_wishlist(self.username))
        print("[OK] Книга видалена зі списку бажань")

    def test_is_in_wishlist(self):
        print("[TEST] Перевірка наявності книги у списку бажань")
        self.manager.add_to_wishlist(self.username, self.isbn2)
        self.assertTrue(self.manager.is_in_wishlist(self.username, self.isbn2))
        print("[OK] Перевірка успішна")

if __name__ == "__main__":
    unittest.main()
