from customer import Customer
from account import Account
from transaction import Transaction
from storage import Storage
import datetime
import random
import uuid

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
        self.customer_list = []
        self.account_list = []
        self.transaction_list = []
        self.current_customer = None
        self.current_account = None
        self.storage = Storage("bank_data.json")

    def create_customer(self, name, phone, email, address):
        if all(isinstance(arg, str) for arg in [name, phone, email, address]):
            new_customer = Customer(name, phone, email, address)
            self.customer_list.append(new_customer)
            print_success(f"Successfully created customer {new_customer.name}")
            self.current_customer = new_customer
            self.storage.append_customer(new_customer)
        else:
            raise TypeError("Some fields are invalid.")
    
    def create_account(self):
        """
        CUSTOMER must be created before create account
        """
        # Recursion
        def create_acc_num(self):
            while True:
                account_num = random.randint(100000, 999999)
                if not self.find_account_by_number(account_num):
                    return account_num

        new_account = Account(create_acc_num(), self.current_customer, 0, datetime.datetime.now())

        # Add to the list
        self.account_list.append(new_account)
        self.storage.append_account(new_account)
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
    
    def perform_deposit(self, amount):      
        if not isinstance(amount, (int, float)) or amount < 0:
            print_error('Invalid amount.')
        
        self.current_account.account_deposit(amount)
        self.storage.update_account(self.current_account)
        print_success('Successfully deposited.')
        self.log_to_transaction(None, self.current_account, amount, "Deposit")
        print(f"Current balance: {self.current_account.balance} $")
    
    def perform_withdraw(self, amount):
        if not isinstance(amount, (int, float)) or amount < 0:
            print_error('Invalid amount.')

        if amount > self.current_account.balance:
            print_error('Insufficent balance.')
        
        self.current_account.account_withdraw(amount)
        self.storage.update_account(self.current_account)
        print_success('Successfully withdrawed.')
        self.log_to_transaction(self.current_account, None, amount, "Withdrawal")
        print(f"Current balance: {self.current_account.balance} $")
    
    def perform_transfer(self, receiver_email, amount):
        if not isinstance(amount, (int, float)) or amount < 0:
            print_error('Invalid amount.')
        
        if amount > self.current_account.balance:
            print_error('Insufficent balance.')

        self.current_account.account_transfer(amount)
        receiver = self.find_account_by_email(receiver_email)
        receiver.balance += amount
        self.storage.update_account(receiver)
        print_success('Successfully deposited.')
        self.log_to_transaction(self.current_account, receiver, amount, "Transfer")
        print(f"Current balance: {self.current_account.balance} $")
    
    def log_to_transaction(self, sender, receiver, amount, description):
        transaction_id = uuid.uuid4()
        date = datetime.datetime.now()
        formatted_date = date.strftime("%Y-%m-%d %H:%M:%S")
        new_transaction = Transaction(transaction_id, sender, receiver, amount, description, formatted_date)
        self.transaction_list.append(new_transaction)
        self.storage.append_transaction(new_transaction)
        print(f"Transaction ID: {transaction_id}")

    def save_data(self):
        self.storage.save_bank_data(self)
    
    def load_data(self):
        self.storage.load_bank_data(self)
    
    def print_current_sate(self):
        current_customer_name = self.current_customer.name if self.current_customer else "N/A"
        current_account_num = self.current_account.account_num if self.current_account else "N/A"
        current_balance = self.current_account.get_balance() if self.current_customer else "Balance: N/A"

        print(
            f"Current Customer: {current_customer_name}\n"
            f"Current Account Number: {current_account_num}\n"
            f"{current_balance}"
        )