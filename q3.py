'''Create Abstract class Payment with: 
• Abstract method pay()
• Abstract method receipt()
Create 2 child classes: GPay and CreditCard — implement both methods.
Create objects and call all methods.'''


from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def receipt(self):
        pass

class GPay(Payment):
    def pay(self):
        print("Paying via GPay")

    def receipt(self):
        print("Generating GPay receipt")

class CreditCard(Payment):
    def pay(self):
        print("Paying via Credit Card")

    def receipt(self):
        print("Generating Credit Card receipt")


gpay = GPay()
gpay.pay()
gpay.receipt()

creditcard = CreditCard()
creditcard.pay()
creditcard.receipt()