# wrapping data into single unit
class User:
    def __init__(self, name, contact):
        self.__name = name
        self.__contact = contact

    def showData(self):
        print(self.__name)
        print(self.__contact)

u = User("USERNAME",987654321)
u.showData()

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print("amount deposited")

    def withdraw(self,amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("amount withdrawn")

    def getBalance(self):
        print(self.__balance)
a = Account("holder name",50000)
a.deposit(10000)
a.getBalance()
a.withdraw(5000)
a.getBalance()
