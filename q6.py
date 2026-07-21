class BankAccount:

    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transaction_history.append(f"Deposited ₹{amount}")
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.transaction_history.append(f"Withdrawn ₹{amount}")
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    def transfer(self, other_account, amount):
        if amount <= self.balance:
            self.balance -= amount
            other_account.balance += amount

            self.transaction_history.append(
                f"Transferred ₹{amount} to {other_account.account_holder}"
            )

            other_account.transaction_history.append(
                f"Received ₹{amount} from {self.account_holder}"
            )

            print("Transfer Successful")
        else:
            print("Insufficient Balance")

    def calculate_interest(self, rate):
        interest = self.balance * rate / 100
        self.balance += interest
        self.transaction_history.append(f"Interest Added ₹{interest}")

    def bonus(self, amount):
        self.balance += amount
        self.transaction_history.append(f"Bonus ₹{amount}")

    def check_balance(self):
        print("Current Balance =", self.balance)

    def show_history(self):
        print("\nTransaction History")
        for item in self.transaction_history:
            print(item)


acc1 = BankAccount("Saurabh", 5000)
acc2 = BankAccount("Rahul", 3000)

acc1.deposit(2000)
acc1.withdraw(1000)
acc1.transfer(acc2, 1500)
acc1.calculate_interest(5)
acc1.bonus(500)

acc1.check_balance()
acc1.show_history()