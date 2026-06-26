class InsufficentBalanceError(Exception):
    pass
class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        if amount >self.balance:
            raise InsufficentBalanceError("Not enough balance")
        self.balance -=amount
        print("Withdraw successfully")
try:
    acc=BankAccount(2000)
    acc.withdraw(4000)
except InsufficentBalanceError as e:
    print("Transaction error",e)
