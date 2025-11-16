import unittest
from src.bookstore.notifications import NotificationManager

class TestNotificationManager(unittest.TestCase):

    def setUp(self):
        print("\n[SETUP] Створення NotificationManager для тестів")
        self.manager = NotificationManager()
        self.username = "ivan"

    def test_send_and_get_notifications(self):
        print("[TEST] Надсилання і отримання повідомлень")
        self.manager.send_notification(self.username, "Нова книга додана!")
        self.manager.send_notification(self.username, "Замовлення відправлено", type_="order")
        notes = self.manager.get_notifications(self.username)
        self.assertEqual(len(notes), 2)
        self.assertEqual(notes[0].message, "Нова книга додана!")
        self.assertEqual(notes[1].type, "order")
        print("[OK] Повідомлення отримані успішно")

    def test_clear_notifications(self):
        print("[TEST] Очищення повідомлень")
        self.manager.send_notification(self.username, "Нова книга додана!")
        self.manager.clear_notifications(self.username)
        self.assertEqual(len(self.manager.get_notifications(self.username)), 0)
        print("[OK] Повідомлення очищено")

if __name__ == "__main__":
    unittest.main()
