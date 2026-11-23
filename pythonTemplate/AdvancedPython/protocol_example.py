from typing import Protocol


class PaymentProcessor(Protocol):

    def process_payment(self, amount: float) -> None:
        ...


class CreditCardPayment:

    def process_payment(self, amount: float) -> None:
        print(f"Processing credit card payment: KES {amount}")


class MobileMoneyPayment:

    def process_payment(self, amount: float) -> None:
        print(f"Processing mobile money payment: KES {amount}")


def checkout(processor: PaymentProcessor, amount: float) -> None:
    processor.process_payment(amount)


# Create payment processors
credit_card = CreditCardPayment()
mobile_money = MobileMoneyPayment()

# Process payments
checkout(credit_card, 1500.0)
checkout(mobile_money, 2500.0)
