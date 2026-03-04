class BankAccount:
    def __init__(self,account_number,customer_name,date_of_opening,balance=0):
        self.account_number = account_number
        self.customer_name = customer_name
        self.date_of_opening = date_of_opening
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return amount

    def withdraw(self,amount):
        if self.balance < amount:
            return "Insufficient balance"
        else:
            self.balance -= amount
            return amount

    def check_balance(self):
        print(f"Current balance: {self.balance}")

    def customer_details(self):
        print(f"Customer Name:", self.customer_name)
        print(f"Account Number:", self.account_number)
        print(f"Date of Opening:", self.date_of_opening)
        print(f"Balance:", self.balance)

my_account = BankAccount("20406","Shem Juma","2026-02-27",1000)

my_account.deposit(500)
print(my_account.withdraw(200))
my_account.check_balance()
my_account.customer_details()
