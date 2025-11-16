class Notification:
    def __init__(self, message: str, type_: str = "info"):
        """
        type_: "info" – звичайне повідомлення
               "order" – статус замовлення
               "offer" – спеціальна пропозиція
        """
        self.message = message
        self.type = type_

class NotificationManager:
    def __init__(self):
        # ключ = username, значення = список Notification
        self.notifications = {}

    def send_notification(self, username: str, message: str, type_: str = "info"):
        notif = Notification(message, type_)
        if username not in self.notifications:
            self.notifications[username] = []
        self.notifications[username].append(notif)

    def get_notifications(self, username: str):
        return self.notifications.get(username, [])

    def clear_notifications(self, username: str):
        self.notifications[username] = []
