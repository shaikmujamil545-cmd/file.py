class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance=amount
            print("Amount Deposited:",amount)
        else:
            print("Invalid Amount")
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
            print("amount withdrawn:",amount)
        else:
            print("insufficient balance")
class ATM(BankAccount):
    def show_details(self):
        print("\n---Account Details---")
        print("Name:",self.name)
        print("balance:",self.get_balance())
acc=ATM("Sana",2000)
acc.show_details()
acc.deposit(500)
acc.withdraw(300)
acc.show_details