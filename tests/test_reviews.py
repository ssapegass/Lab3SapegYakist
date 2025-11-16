import unittest
from src.bookstore.reviews import ReviewManager

class TestReviewManager(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення ReviewManager для тестів")
        self.manager = ReviewManager()
        self.isbn = "1111"

    def test_add_review(self):
        print("[TEST] Додавання відгуку")
        review = self.manager.add_review(self.isbn, "ivan", "Чудова книга!")
        self.assertEqual(len(self.manager.get_reviews(self.isbn)), 1)
        print(f"[OK] Відгук додано: {review.text}")

    def test_edit_review(self):
        print("[TEST] Редагування відгуку")
        self.manager.add_review(self.isbn, "ivan", "Чудова книга!")
        self.manager.edit_review(self.isbn, 0, "Надзвичайна книга!")
        self.assertEqual(self.manager.get_reviews(self.isbn)[0].text, "Надзвичайна книга!")
        print("[OK] Відгук успішно відредаговано")

    def test_delete_review(self):
        print("[TEST] Видалення відгуку")
        self.manager.add_review(self.isbn, "ivan", "Чудова книга!")
        self.manager.delete_review(self.isbn, 0)
        self.assertEqual(len(self.manager.get_reviews(self.isbn)), 0)
        print("[OK] Відгук видалено успішно")

if __name__ == "__main__":
    unittest.main()
