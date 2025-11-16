from src.bookstore.inventory import Inventory

class WishlistManager:
    def __init__(self):
        # ключ = username, значення = список ISBN книг
        self.wishlists = {}

    def add_to_wishlist(self, username: str, isbn: str):
        if username not in self.wishlists:
            self.wishlists[username] = []
        if isbn not in self.wishlists[username]:
            self.wishlists[username].append(isbn)

    def remove_from_wishlist(self, username: str, isbn: str):
        if username in self.wishlists and isbn in self.wishlists[username]:
            self.wishlists[username].remove(isbn)

    def get_wishlist(self, username: str):
        return self.wishlists.get(username, [])

    def is_in_wishlist(self, username: str, isbn: str):
        return username in self.wishlists and isbn in self.wishlists[username]
