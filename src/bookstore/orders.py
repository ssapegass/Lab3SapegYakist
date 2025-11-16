from src.bookstore.inventory import Inventory

class Customer:
    def __init__(self, name: str, contact: str):
        self.name = name
        self.contact = contact


class Order:
    def __init__(self, customer: Customer):
        self.customer = customer
        self.books = {}  # ключ = ISBN, значення = {"book": Book, "quantity": int}
        self.total_price = 0
        self.status = "в обробці"  # статус: в обробці, відправлено, доставлено

    def add_book(self, inventory: Inventory, isbn: str, quantity: int):
        """
        Додає книгу до замовлення і зменшує кількість у інвентарі.
        Підраховує загальну вартість з урахуванням знижки.
        """
        # Перевірка та зменшення кількості у інвентарі
        inventory.purchase_book(isbn, quantity)

        # Отримуємо об'єкт книги
        book = inventory.books[isbn]

        # Додаємо до замовлення
        if isbn in self.books:
            self.books[isbn]["quantity"] += quantity
        else:
            self.books[isbn] = {"book": book, "quantity": quantity}

        # Оновлюємо загальну вартість з урахуванням знижки
        price_per_book = inventory.get_price(isbn)
        self.total_price += price_per_book * quantity

    def return_book(self, inventory: Inventory, isbn: str, quantity: int):
        """
        Обробка повернення книги.
        """
        if isbn not in self.books:
            raise ValueError("Книга не входить до цього замовлення.")

        if self.books[isbn]["quantity"] < quantity:
            raise ValueError("Повертається більше екземплярів, ніж було куплено.")

        # Зменшуємо кількість у замовленні
        self.books[isbn]["quantity"] -= quantity
        if self.books[isbn]["quantity"] == 0:
            del self.books[isbn]

        # Додаємо назад до інвентарю
        inventory.books[isbn].quantity += quantity

        # Зменшуємо загальну вартість з урахуванням ціни знижки
        price_per_book = inventory.get_price(isbn)
        self.total_price -= price_per_book * quantity

    def update_status(self, new_status: str):
        """
        Оновлює статус замовлення.
        """
        self.status = new_status
