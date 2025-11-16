import unittest
from src.bookstore.users import UserManager

class TestUserManager(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення UserManager для тестів")
        self.manager = UserManager()
        self.manager.register("ivan", "password123", "ivan@example.com")

    def test_register_success(self):
        print("[TEST] Успішна реєстрація нового користувача")
        user = self.manager.register("olena", "mypassword", "olena@example.com")
        self.assertIn("olena", self.manager.users)
        print(f"[OK] Користувач {user.username} зареєстрований")

    def test_register_duplicate_username(self):
        print("[TEST] Реєстрація з існуючим username")
        with self.assertRaises(ValueError):
            self.manager.register("ivan", "newpass", "ivan2@example.com")
        print("[OK] Помилка при дублюванні username оброблена")

    def test_login_success(self):
        print("[TEST] Успішний вхід користувача")
        result = self.manager.login("ivan", "password123")
        self.assertTrue(result)
        self.assertIn("ivan", self.manager.logged_in_users)
        print("[OK] Користувач увійшов успішно")

    def test_login_wrong_password(self):
        print("[TEST] Вхід з неправильним паролем")
        with self.assertRaises(ValueError):
            self.manager.login("ivan", "wrongpass")
        print("[OK] Некоректний пароль оброблено")

    def test_update_password(self):
        print("[TEST] Зміна пароля користувача")
        self.manager.update_user_password("ivan", "newpass123")
        self.assertTrue(self.manager.users["ivan"].check_password("newpass123"))
        print("[OK] Пароль оновлено успішно")

    def test_update_email(self):
        print("[TEST] Зміна email користувача")
        self.manager.update_user_email("ivan", "ivan_new@example.com")
        self.assertEqual(self.manager.users["ivan"].email, "ivan_new@example.com")
        print("[OK] Email оновлено успішно")

    def test_logout(self):
        print("[TEST] Вихід користувача")
        self.manager.login("ivan", "password123")
        self.manager.logout("ivan")
        self.assertNotIn("ivan", self.manager.logged_in_users)
        print("[OK] Користувач вийшов успішно")

if __name__ == "__main__":
    unittest.main()
