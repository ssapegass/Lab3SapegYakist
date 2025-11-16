import hashlib

class User:
    def __init__(self, username: str, password: str, email: str):
        self.username = username
        self.password_hash = self._hash_password(password)
        self.email = email

    def _hash_password(self, password: str):
        return hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password: str):
        return self.password_hash == self._hash_password(password)

    def update_password(self, new_password: str):
        self.password_hash = self._hash_password(new_password)

    def update_email(self, new_email: str):
        self.email = new_email


class UserManager:
    def __init__(self):
        self.users = {}  # ключ = username, значення = User
        self.logged_in_users = set()

    def register(self, username: str, password: str, email: str):
        if username in self.users:
            raise ValueError("Користувач з таким username вже існує!")
        user = User(username, password, email)
        self.users[username] = user
        return user

    def login(self, username: str, password: str):
        if username not in self.users:
            raise ValueError("Користувач не знайдений!")
        user = self.users[username]
        if not user.check_password(password):
            raise ValueError("Неправильний пароль!")
        self.logged_in_users.add(username)
        return True

    def logout(self, username: str):
        self.logged_in_users.discard(username)

    def update_user_password(self, username: str, new_password: str):
        if username not in self.users:
            raise ValueError("Користувач не знайдений!")
        self.users[username].update_password(new_password)

    def update_user_email(self, username: str, new_email: str):
        if username not in self.users:
            raise ValueError("Користувач не знайдений!")
        self.users[username].update_email(new_email)
