from payments.payment_method import PaymentMethod


class MobileMoneyPayment(PaymentMethod):
    def __init__(self, phone_number):
        if not phone_number.strip():
            raise ValueError("Mobile money phone number is required.")
        self.__phone_number = phone_number.strip()

    @property
    def method_name(self):
        return "Mobile Money"

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Payment must be greater than zero.")
        # Demonstration only: no real mobile-money transaction is performed.
        return True
