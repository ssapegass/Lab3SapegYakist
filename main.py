from src.bookstore.inventory import Inventory, Book
from src.bookstore.orders import Customer, Order
from src.bookstore.users import UserManager
from src.bookstore.reviews import ReviewManager
from src.bookstore.wishlist import WishlistManager
from src.bookstore.notifications import NotificationManager

# --- Створення модулів ---
inventory = Inventory()
users = UserManager()
reviews = ReviewManager()
wishlist = WishlistManager()
notifications = NotificationManager()

# --- Додаємо книги в інвентар ---
book1 = Book(title="Мистецтво війни", author="Сунь-цзи", isbn="1111", price=200, quantity=5)
book2 = Book(title="1984", author="Джордж Орвелл", isbn="2222", price=300, quantity=3)
inventory.add_book(book1)
inventory.add_book(book2)

# --- Реєстрація користувача ---
users.register("ivan", "password123", "ivan@example.com")
users.login("ivan", "password123")

# --- Створення клієнта та замовлення ---
customer = Customer("Іван", "ivan@example.com")
order = Order(customer)

# --- Покупка книг ---
order.add_book(inventory, isbn="1111", quantity=2)
order.add_book(inventory, isbn="2222", quantity=1)
print(f"Загальна вартість замовлення: {order.total_price} грн")

# --- Додавання книги в список бажань ---
wishlist.add_to_wishlist("ivan", "2222")
print(f"Список бажань користувача: {wishlist.get_wishlist('ivan')}")

# --- Додавання відгуку ---
reviews.add_review("1111", "ivan", "Чудова книга!")
print(f"Відгуки на 'Мистецтво війни': {[r.text for r in reviews.get_reviews('1111')]}")

# --- Сповіщення ---
notifications.send_notification("ivan", "Нова книга додана!", type_="info")
notifications.send_notification("ivan", "Замовлення відправлено", type_="order")
print(f"Повідомлення для користувача: {[n.message for n in notifications.get_notifications('ivan')]}")

# --- Повернення книги ---
order.return_book(inventory, isbn="1111", quantity=1)
print(f"Залишок книг в замовленні після повернення: {order.books.get('1111', {}).get('quantity', 0)}")
print(f"Загальна вартість після повернення: {order.total_price} грн")

# --- Статус замовлення ---
order.update_status("відправлено")
print(f"Статус замовлення: {order.status}")
