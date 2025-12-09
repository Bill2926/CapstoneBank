from customer import Customer
from account import Account
from transaction import Transaction
from storage.customerRepo import CustomerRepo
from storage.accountRepo import AccountRepo
from storage.transactionRepo import TransactionRepo
from database.db import DB
import datetime
import random
from decimal import Decimal, InvalidOperation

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
        self.customer_repo = CustomerRepo(self.db)
        self.account_repo = AccountRepo(self.db)
        self.transaction_repo = TransactionRepo(self.db)

    def create_customer(self, name, phone, email, address):
        if all(isinstance(arg, str) for arg in [name, phone, email, address]):

            emailExisted = self.customer_repo.get_by_email(email)
            phoneExisted = self.customer_repo.get_by_phone_num(phone)

            if emailExisted:
                raise ValueError("This email is already registered.")

            if phoneExisted:
                raise ValueError("This phone number is already registered.")

            new_customer = Customer(name, phone, email, address)
            self.customer_repo.insert_cust(new_customer)

            print_success(f"Successfully created customer {new_customer.name}")
            return new_customer   # optional but useful later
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
        return new_account
    
    def perform_deposit(self, amount, description):
        try: amount = Decimal(amount)
        except:
            raise ValueError("Invalid amount")
              
        if not isinstance(amount, (int, float, Decimal)) or amount < 0:
            raise ValueError("Invalid amount")
        
        self.current_account.account_deposit(amount)
        self.db.cursor.execute(f"UPDATE account SET balance = balance + {amount} WHERE account_num = {self.current_account.account_num}")
        self.db.commit_query()
        self.log_to_transaction("DEPOSIT", None, self.current_account.account_num, amount, description)

    def perform_withdraw(self, amount, description):
        try: amount = Decimal(amount)
        except:
            raise ValueError("Invalid amount")
              
        if not isinstance(amount, (int, float, Decimal)) or amount < 0:
            raise ValueError("Invalid amount")
        
        if amount > self.current_account.balance:
            raise ValueError('Insufficent balance.')

        self.current_account.account_withdraw(amount)
        self.db.cursor.execute(f"UPDATE account SET balance = balance - {amount} WHERE account_num = {self.current_account.account_num}")
        self.db.commit_query()
        self.log_to_transaction("WITHDRAW", self.current_account.account_num, None, amount, description)

    def perform_transfer(self, receiver_acc, amount, description):
        # Target acc is an ACCOUNT Object.
        try: amount = Decimal(amount)
        except:
            raise ValueError("Invalid amount")
        
        if not isinstance(amount, (int, float, Decimal)) or amount < 0:
            raise ValueError("Invalid amount")
        
        if amount > self.current_account.balance:
            raise ValueError("Insufficent balance.")

        self.current_account.account_transfer(amount)
        receiver_acc.balance += amount

        # Change in database:
        self.db.cursor.execute(f"UPDATE account SET balance = balance - {amount} WHERE account_num = {self.current_account.account_num}")
        self.db.commit_query()
        self.db.cursor.execute(f"UPDATE account SET balance = balance + {amount} WHERE account_num = {receiver_acc.account_num}")
        self.db.commit_query()
        self.log_to_transaction("TRANSFER", self.current_account.account_num, receiver_acc.account_num, amount, description)
    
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
        self.current_account.balance = account_balance = row["balance"]
        return account_balance