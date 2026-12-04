# Bank Account Management System
import datetime
import threading
import time
import interest

# Q9 - Custom Exception
class InvalidTransaction(Exception):
    pass

# Q1 - Create BankAccount class and constructor
class BankAccount:

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.__balance = balance

        # Q7 - Store account creation date
        self.date = datetime.datetime.now()

    # Q2 - Display account details
    def display(self):
        print("\nAccount Number:", self.acc_no)
        print("Customer Name:", self.name)
        print("Balance:", self.__balance)
        print("Creation Date:", self.date)

    # Q3 - Getter method
    def get_balance(self):
        return self.__balance

    # Q3 - Setter method
    def set_balance(self, amount):

        if amount < 0:
            raise InvalidTransaction("Balance cannot be negative")

        self.__balance = amount

    # Q4 and Q6 - Deposit money with exception handling
    def deposit(self, amount):

        try:
            if amount <= 0:
                raise InvalidTransaction("Invalid deposit amount")

            self.set_balance(self.get_balance() + amount)

            print("Money deposited successfully")
            print("Total Balance:", self.get_balance())

        except InvalidTransaction as e:
            print("Error:", e)

    # Q4 and Q6 - Withdraw money with exception handling
    def withdraw(self, amount):

        try:
            if amount <= 0:
                raise InvalidTransaction("Invalid amount")

            if amount > self.get_balance():
                raise InvalidTransaction("Insufficient balance")

            self.set_balance(self.get_balance() - amount)

            print("Money withdrawn successfully")
            print("Remaining Balance:", self.get_balance())

        except InvalidTransaction as e:
            print("Error:", e)

    # Q7 - Calculate interest using interest.py
    def show_interest(self):

        today = datetime.datetime.now()

        days = (today - self.date).days

        si = interest.calculate_interest(
            self.get_balance(), 5, days )

        print("\nAccount Created:", self.date)
        print("Total Days:", days)
        print("Interest:", si)

    # Q9 - Operator Overloading
    def __gt__(self, other):
        return self.get_balance() > other.get_balance()

# Q5 - Create Bank class to store multiple accounts
class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, acc):
        self.accounts.append(acc)
        print("Account added successfully")

    def show_accounts(self):
        print("\nAll Bank Accounts")
        for acc in self.accounts:
            acc.display()

# Q8 - Inheritance
class SavingsAccount(BankAccount):
    def __init__(self, acc_no, name, balance):

        super().__init__(acc_no, name, balance)

class CurrentAccount(BankAccount):
    def __init__(self, acc_no, name, balance):

        super().__init__(acc_no, name, balance)

# Q10 - Function for generating bank report
def bank_report(bank):

    print("\nGenerating Bank Report...")

    time.sleep(2)

    bank.show_accounts()

    print("\nReport Generated Successfully")

# Main Program
# Q1 and Q2 - Create objects
b1 = BankAccount(101, "Rohan", 5000)

b1.display()

# Q3 - Check balance using getter
print("\nCurrent Balance:", b1.get_balance())

# Q4 and Q6 - Deposit and withdraw
b1.deposit(2000)

b1.withdraw(1000)

b1.deposit(-500)

b1.withdraw(50000)

# Q5 - Store accounts in Bank class
bank = Bank()
bank.add_account(b1)

# Q8 - Create child class objects
s1 = SavingsAccount(102, "Sohan", 10000)

c1 = CurrentAccount(103, "Amit", 20000)

bank.add_account(s1)

bank.add_account(c1)


# Q7 - Show interest
b1.show_interest()

# Q9 - Compare two account balances
print("\nBalance Comparison")
if c1 > s1:
    print("Current Account has more balance")
else:
    print("Savings Account has more or equal balance")

# Q10 - Create a thread for bank report
t1 = threading.Thread(target=bank_report, args=(bank,))

t1.start()

t1.join()

print("\nProgram Completed")
