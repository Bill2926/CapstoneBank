from customer import Customer
from enum import Enum

class AccountType(Enum):
    SILVER = 'Silver'
    GOLD = 'Gold'
    PLATINUM = 'Platinum'

class Account:
    def __init__(self, account_num, customer, balance, creation_date, account_type=None):
        if account_type is None:
            account_type = AccountType.SILVER

        if not isinstance(account_type, AccountType):
            raise ValueError(f"Invalid account type.")
        
        if not isinstance(customer, Customer):
            raise ValueError(f"Invalid customer.")

        self.account_num = account_num
        self.customer = customer
        self.balance = balance
        self.account_type = account_type
        self.creation_date = creation_date
    
    def show_account_info(self):
        return f"Account number: {self.account_num}\nCustomer: {self.customer.name}\nBalance: {self.balance} $\nAccount type: {self.account_type.value}\nCreation date: {self.creation_date}"
    
    def get_balance(self):
        return f"Account balance: {self.balance:.2f} $"

    def account_deposit(self, amount):
        self.balance += amount

    def account_withdraw(self, amount):
        self.balance -= amount
    
    def account_transfer(self, amount):
        self.balance -= amount