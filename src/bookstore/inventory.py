class Book:
    def __init__(self, title, author, isbn, price, quantity, genre=None):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.price = price
        self.quantity = quantity
        self.genre = genre
        self.ratings = []  # список оцінок


class Inventory:
    def __init__(self):
        self.books = {}       # ключ = ISBN, значення = Book
        self.discounts = {}   # ключ = ISBN або жанр, значення = відсоток знижки

    # -------------------- Керування інвентарем --------------------
    def add_book(self, book: Book):
        if book.isbn in self.books:
            raise ValueError(f"Книга з ISBN {book.isbn} вже існує в інвентарі!")
        self.books[book.isbn] = book

    # -------------------- Покупка книги --------------------
    def purchase_book(self, isbn: str, quantity: int):
        if isbn not in self.books:
            raise ValueError(f"Книга з ISBN {isbn} не знайдена в інвентарі!")

        book = self.books[isbn]
        if book.quantity < quantity:
            raise ValueError(f"Недостатня кількість книг. Є {book.quantity}, замовлено {quantity}.")

        # Зменшуємо кількість після покупки
        book.quantity -= quantity

    # -------------------- Рейтинг книг --------------------
    def add_rating(self, isbn: str, rating: int):
        if isbn not in self.books:
            raise ValueError(f"Книга з ISBN {isbn} не знайдена!")

        if rating < 1 or rating > 5:
            raise ValueError("Рейтинг повинен бути від 1 до 5 зірок!")

        self.books[isbn].ratings.append(rating)

    def get_average_rating(self, isbn: str):
        if isbn not in self.books:
            raise ValueError(f"Книга з ISBN {isbn} не знайдена!")

        ratings = self.books[isbn].ratings
        if not ratings:
            return 0
        return sum(ratings) / len(ratings)

    # -------------------- Пошук книг --------------------
    def search_books(self, title=None, author=None, isbn=None, genre=None):
        results = []

        for book in self.books.values():
            if title and title.lower() not in book.title.lower():
                continue
            if author and author.lower() not in book.author.lower():
                continue
            if isbn and isbn != book.isbn:
                continue
            if genre and genre.lower() != (book.genre.lower() if book.genre else ""):
                continue
            results.append(book)

        return results

    # -------------------- Управління знижками --------------------
    def set_discount(self, isbn=None, genre=None, percent=0):
        if percent < 0 or percent > 100:
            raise ValueError("Знижка повинна бути від 0 до 100%")
        if isbn:
            self.discounts[isbn] = percent
        elif genre:
            self.discounts[genre.lower()] = percent
        else:
            raise ValueError("Потрібно вказати ISBN або жанр для знижки")

    def get_price(self, isbn: str):
        if isbn not in self.books:
            raise ValueError(f"Книга з ISBN {isbn} не знайдена!")

        book = self.books[isbn]
        discount = 0

        # Перевіряємо знижку на книгу
        if isbn in self.discounts:
            discount = self.discounts[isbn]
        # Або на жанр
        elif book.genre and book.genre.lower() in self.discounts:
            discount = self.discounts[book.genre.lower()]

        final_price = book.price * (1 - discount / 100)
        return round(final_price, 2)
