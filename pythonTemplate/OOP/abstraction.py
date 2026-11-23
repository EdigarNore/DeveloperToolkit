
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass


class MpesaPayment(Payment):

    def process_payment(self, amount):
        print(f"Processing M-Pesa payment of KES {amount}")


class CardPayment(Payment):

    def process_payment(self, amount):
        print(f"Processing card payment of KES {amount}")


mpesa = MpesaPayment()
card = CardPayment()

mpesa.process_payment(1500)
card.process_payment(2500)
