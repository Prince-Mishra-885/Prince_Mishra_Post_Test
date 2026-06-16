'''Q1. Create a class BankAccount with:
• Private variable __balance = 10000 
• Method deposit(amount) → add to balance and print new balance 
• Method withdraw(amount) → if amount > balance print 'Insufficient!', else deduct 
• Method get_balance() → print current balance 
Create 2 objects and perform deposit and withdraw operations on both.'''

class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print(f"New balance after deposit: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print(f"New balance after withdrawal: {self.__balance}")

    def get_balance(self):
        print(f"Current balance: {self.__balance}")


acc1 = BankAccount()
acc1.deposit(5000)
acc1.withdraw(2000)
acc1.get_balance()


acc2 = BankAccount()
acc2.deposit(3000)
acc2.withdraw(15000)
acc2.get_balance()
