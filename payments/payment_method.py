from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Abstract interface implemented by each payment type."""

    @property
    @abstractmethod
    def method_name(self):
        pass

    @abstractmethod
    def process(self, amount):
        pass
