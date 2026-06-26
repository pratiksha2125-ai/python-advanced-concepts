

# Encapsulation
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance # private variable

    def deposite(self,amount):
        if amount>0:
            self.__balance+=amount
    def withdraw(self,amount):
        if 0<amount <=self.__balance:
            self.__balance-=amount
        else:
            print("Invalid amount to withdraw")
    def get_balance(self):
        return self.__balance
acc1=BankAccount("Pratiksha",50000)
print("1s",acc1.get_balance())

acc1.deposite(5000)
print("After deposite ",acc1.get_balance())

acc1.withdraw(1000)
print("After withdraw ",acc1.get_balance())



