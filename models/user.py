from abc import ABC


class User(ABC):
    """Base class containing information shared by system users."""

    def __init__(self, user_id: str, name: str, email: str):
        if not user_id.strip():
            raise ValueError("User ID cannot be empty.")
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if "@" not in email or "." not in email:
            raise ValueError("Enter a valid email address.")

        self.__user_id = user_id.strip()
        self.__name = name.strip()
        self.__email = email.strip().lower()

    @property
    def user_id(self):
        return self.__user_id

    @property
    def name(self):
        return self.__name

    @property
    def email(self):
        return self.__email
