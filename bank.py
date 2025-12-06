from customer import Customer
from account import Account
from transaction import Transaction
from storage.customerRepo import CustomerRepo
from storage.accountRepo import AccountRepo
from storage.transactionRepo import TransactionRepo
from database.db import DB
import datetime
import random
from decimal import Decimal

class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_error(text):
    print(f"{Colors.RED}{Colors.BOLD}ERROR: {text}{Colors.RESET}")

def print_success(text):
    print(f"{Colors.GREEN}{Colors.BOLD}SUCCESS: {text}{Colors.RESET}")

def print_warning(text):
    print(f"{Colors.YELLOW}{Colors.BOLD}WARNING: {text}{Colors.RESET}")

class Bank:
    def __init__(self):
        self.current_customer = None
        self.current_account = None
        self.db = DB()
        self.customer_repo = CustomerRepo()
        self.account_repo = AccountRepo()
        self.transaction_repo = TransactionRepo()

    def create_customer(self, name, phone, email, address):
        if all(isinstance(arg, str) for arg in [name, phone, email, address]):
            new_customer = Customer(name, phone, email, address)
            self.customer_repo.insert_cust(new_customer)
            current_cust = self.customer_repo.get_by_email(email)
            print_success(f"Successfully created customer {new_customer.name}")
            self.current_customer = current_cust
        else:
            raise TypeError("Some fields are invalid.")
    
    def create_account(self, customer, password):
        """
        CUSTOMER must be created before create account
        """
        def create_acc_num():
            while True:
                account_num = random.randint(100000, 999999)
                if not self.account_repo.get_by_acc_num(account_num):
                    return account_num

        new_account = Account(create_acc_num(), customer, password, 0, datetime.datetime.now())
        self.account_repo.insert_account(new_account)
        self.current_account = new_account
        print_success(f"Successfully created account.")
        print(new_account.show_account_info())
        return new_account
    
    def find_account_by_email(self, email):
        email = email.lower().strip()
        for acc in self.customer_list:
            if acc.cust.email == email:
                return acc
        return None

    def find_customer_by_email(self, email):
        email = email.lower().strip()
        for cust in self.customer_list:
            if cust.email == email:
                return cust
        return None

    def find_account_by_number(self, account_num):
        """Find account by account number"""
        for account in self.account_list:
            if str(account.account_num) == str(account_num):
                return account
        return None
    
    def perform_deposit(self, amount, description):      
        if not isinstance(amount, (int, float, Decimal)) or amount < 0:
            print_error('Invalid amount.')
            return
        
        self.current_account.account_deposit(amount)
        self.db.cursor.execute(f"UPDATE account SET balance = balance + {amount} WHERE account_num = {self.current_account.account_num}")
        self.db.commit_query()
        self.log_to_transaction("DEPOSIT", None, self.current_account.account_num, amount, description)
        self.fetch_balance()

    def perform_withdraw(self, amount, description):
        if not isinstance(amount, (int, float, Decimal)) or amount < 0:
            print_error('Invalid amount.')
            return
        if amount > self.current_account.balance:
            print_error('Insufficent balance.')
            return
            
        self.current_account.account_withdraw(amount)
        self.db.cursor.execute(f"UPDATE account SET balance = balance - {amount} WHERE account_num = {self.current_account.account_num}")
        self.db.commit_query()
        print_success('Successfully withdrawed.')
        self.log_to_transaction("WITHDRAW", self.current_account.account_num, None, amount, description)
        self.fetch_balance()

    def perform_transfer(self, receiver_acc, amount, description):
        if not isinstance(amount, (int, float, Decimal)) or amount < 0:
            print_error('Invalid amount.')
            return
        
        if amount > self.current_account.balance:
            print_error('Insufficent balance.')
            return

        self.current_account.account_transfer(amount)
        receiver_acc.balance += amount

        # Change in database:
        self.account_repo.change_balance('sub', self.current_account, amount)
        self.account_repo.change_balance('add', receiver_acc, amount)

        print_success('Successfully transfered.')
        self.log_to_transaction("TRANSFER", self.current_account.account_num, receiver_acc.account_num, amount, description)
        self.fetch_balance()
    
    def log_to_transaction(self, trans_type, sen, rec, amount, desc):
        new_transaction = Transaction(trans_type, sen, rec, amount, desc, datetime.datetime.now())
        self.transaction_repo.insert_transaction(new_transaction)
        print("Inserted to XAMPP")

    def print_current_sate(self):
        current_customer_name = self.current_customer.name if self.current_customer else "N/A"
        current_account_num = self.current_account.account_num if self.current_account else "N/A"
        current_balance = self.current_account.get_balance() if self.current_account else "Balance: N/A"

        print(
            f"Current Customer: {current_customer_name}\n"
            f"Current Account Number: {current_account_num}\n"
            f"{current_balance}"
        )
    
    def fetch_balance(self):
        self.db.cursor.execute(f"SELECT balance FROM account WHERE account_num = {self.current_account.account_num}")
        row = self.db.cursor.fetchone()
        account_balance = row["balance"]
        print(f"Current Balance: {account_balance} $")