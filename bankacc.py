class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.interest_rate = 0.02  

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"Deposited {amount}. Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance ")
        else:
            self.balance = self.balance - amount
            print(f"Withdraw {amount}. Balance: {self.balance}")

    def check_balance(self):
        print(f"Balance for {self.name}: {self.balance}")

    def yearly_interest(self):
        interest = self.balance * self.interest_rate
        print(f"Yearly interest: {interest}")
              
class SavingsAccount(BankAccount):
    def __init__(self, name, balance=0): 
        super().__init__(name, balance)
        self.interest_rate = 0.03  

acc = BankAccount("Shimna", 5000)
acc.deposit(1000)
acc.withdraw(8000)
acc.check_balance()
acc.yearly_interest()

print("\n--- Savings Account ---\n")

savings = SavingsAccount("Shimna", 10000)
savings.deposit(5000)
savings.withdraw(3000)
savings.check_balance()
savings.yearly_interest()