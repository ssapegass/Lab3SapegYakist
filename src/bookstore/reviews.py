from src.bookstore.inventory import Book

class Review:
    def __init__(self, user: str, text: str):
        self.user = user
        self.text = text

class ReviewManager:
    def __init__(self):
        # ключ = ISBN книги, значення = список Review
        self.reviews = {}

    def add_review(self, isbn: str, user: str, text: str):
        review = Review(user, text)
        if isbn not in self.reviews:
            self.reviews[isbn] = []
        self.reviews[isbn].append(review)
        return review

    def edit_review(self, isbn: str, index: int, new_text: str):
        if isbn not in self.reviews or index >= len(self.reviews[isbn]):
            raise ValueError("Відгук не знайдено")
        self.reviews[isbn][index].text = new_text

    def delete_review(self, isbn: str, index: int):
        if isbn not in self.reviews or index >= len(self.reviews[isbn]):
            raise ValueError("Відгук не знайдено")
        del self.reviews[isbn][index]

    def get_reviews(self, isbn: str):
        return self.reviews.get(isbn, [])
