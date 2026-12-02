from datetime import datetime
from uuid import uuid4


class Contribution:
    def __init__(self, student, amount, payment_method):
        if amount <= 0:
            raise ValueError("Contribution amount must be greater than zero.")

        self.__student = student
        self.__amount = float(amount)
        self.__payment_method = payment_method
        self.__date = datetime.now()
        self.__reference = str(uuid4())[:8].upper()

    @property
    def student(self):
        return self.__student

    @property
    def amount(self):
        return self.__amount

    @property
    def payment_method(self):
        return self.__payment_method

    @property
    def date(self):
        return self.__date

    @property
    def reference(self):
        return self.__reference
