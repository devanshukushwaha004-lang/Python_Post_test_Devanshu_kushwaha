class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print(self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance = self.__balance - amount

    def get_balance(self):
        print(self.__balance)

b1 = BankAccount()
b2 = BankAccount()

b1.deposit(500)
b1.withdraw(200)
b1.get_balance()

b2.deposit(1000)
b2.withdraw(20000)
b2.get_balance()