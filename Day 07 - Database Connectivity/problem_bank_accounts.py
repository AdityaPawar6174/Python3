# bank_accounts

class BalanceException(Exception):
    pass

class BankAccount:
    def __init__(self, initial_amnt, account_name):
        self.balance = initial_amnt
        self.name = account_name

    def get_balance(self):
        print(f"Current balance for {self.name} is: {self.balance}")

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount:.2f}. Updated balance: {self.balance:.2f}")

    def viable_transaction(self, amount):
        if self.balance >= amount:
            return True
        else:
            raise BalanceException(f"Sorry account only has a balance amount: {self.balance:.2f}")

    def withdraw(self, amount):
        try:
            if self.viable_transaction(amount):
                self.balance -= amount
                print(f"Withdraw {amount:.2f}. Updated balance: {self.balance:.2f}")
        except BalanceException as error:
            print(error)