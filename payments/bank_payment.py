from payments.payment_method import PaymentMethod


class BankPayment(PaymentMethod):
    def __init__(self, bank_reference):
        if not bank_reference.strip():
            raise ValueError("Bank reference is required.")
        self.__bank_reference = bank_reference.strip()

    @property
    def method_name(self):
        return "Bank Transfer"

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Payment must be greater than zero.")
        # Demonstration only: no real bank transaction is performed.
        return True
