
from abc import ABC, abstractmethod


# Base class for all payment methods
class Payment(ABC):

    @abstractmethod
    def display_info(self):
        pass

    @abstractmethod
    def pay(self, amount):
        pass


# Card payment implementation 
class CardPayment(Payment):

    def __init__(self, card_no, name, gateway_name):
        self.card_no = card_no
        self.name = name
        self.gateway_name = gateway_name

    def display_info(self):
        return f"{self.gateway_name} Card - ****{self.card_no[-4:]}, Holder: {self.name}"

    def pay(self, amount):
        if amount <= 0:
            return False

        print(f"{self.gateway_name}: Rs.{amount} charged to card ****{self.card_no[-4:]}")
        return True


# UPI payment implementation
class UPIPayment(Payment):

    def __init__(self, user_id, gateway_name):
        self.user_id = user_id
        self.gateway_name = gateway_name

    def display_info(self):
        return f"{self.gateway_name} UPI - {self.user_id}"

    def pay(self, amount):
        if amount <= 0:
            return False

        print(f"{self.gateway_name}: Rs.{amount} payment request sent to {self.user_id}")
        return True


# Abstract factory
class PaymentFactory(ABC):

    @abstractmethod
    def get_payment(self, payment_type, **data):
        pass


# Razorpay factory
class RazorpayFactory(PaymentFactory):

    def get_payment(self, payment_type, **data):

        if payment_type == "card":
            return CardPayment(
                data["card_no"],
                data["name"],
                "Razorpay"
            )

        elif payment_type == "upi":
            return UPIPayment(data["user_id"], "Razorpay")

        else:
            raise ValueError("Invalid Razorpay payment option")


# Stripe factory
class StripeFactory(PaymentFactory):

    def get_payment(self, payment_type, **data):

        if payment_type == "card":
            return CardPayment(
                data["card_no"],
                data["name"],
                "Stripe"
            )

        elif payment_type == "upi":
            return UPIPayment(data["user_id"], "Stripe")

        else:
            raise ValueError("Invalid Stripe payment option")


# Payment aggregator
class PaymentAggregator(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def create_factory(self):
        pass

    def execute_payment(self, payment_type, amount, **data):

        factory = self.create_factory()
        payment_obj = factory.get_payment(payment_type, **data)

        print(payment_obj.display_info())

        return payment_obj.pay(amount)


# Razorpay aggregator
class RazorpayAggregator(PaymentAggregator):

    def __init__(self):
        super().__init__("Razorpay")

    def create_factory(self):
        return RazorpayFactory()


# Stripe aggregator
class StripeAggregator(PaymentAggregator):

    def __init__(self):
        super().__init__("Stripe")

    def create_factory(self):
        return StripeFactory()


# Gateway selection
class GatewaySelector:

    available_gateways = {
        "1": StripeAggregator,
        "2": RazorpayAggregator
    }

    @classmethod
    def choose_gateway(cls, option):

        selected = cls.available_gateways.get(option)

        if selected is None:
            raise ValueError("Please select a valid gateway")

        return selected()


# Main function
def main():

    print("\n===== PAYMENT SYSTEM =====")
    print("1. Stripe")
    print("2. Razorpay")

    gateway_option = input("Select gateway: ")

    try:
        payment_gateway = GatewaySelector.choose_gateway(gateway_option)

        print("\nChoose Payment Method:")
        print("1. Card")
        print("2. UPI")

        payment_option = input("Enter option: ")

        if payment_option == "1":
            payment_type = "card"

            data = {
                "card_no": input("Enter card number: "),
                "name": input("Enter card holder name: ")
            }

        elif payment_option == "2":
            payment_type = "upi"

            data = {
                "user_id": input("Enter UPI ID: ")
            }

        else:
            print("Invalid payment method")
            return

        amount = float(input("Enter amount: "))

        print("\n===== PROCESSING PAYMENT =====")

        status = payment_gateway.execute_payment(
            payment_type,
            amount,
            **data
        )

        print("\n===== TRANSACTION STATUS =====")
        print("Payment Successful" if status else "Payment Failed")

    except ValueError as err:
        print("Error:", err)


if __name__ == "__main__":
    main()
