from payments.payment_method import PaymentMethod


class CashPayment(PaymentMethod):
    @property
    def method_name(self):
        return "Cash"

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Payment must be greater than zero.")
        return True
