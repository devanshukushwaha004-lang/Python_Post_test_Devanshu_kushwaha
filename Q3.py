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
        print("Payment done using GPay")

    def receipt(self):
        print("GPay receipt printed")

class CreditCard(Payment):
    def pay(self):
        print("Payment done using Credit Card")

    def receipt(self):
        print("Credit Card receipt printed")

g = GPay()
g.pay()
g.receipt()

c = CreditCard()
c.pay()
c.receipt()
