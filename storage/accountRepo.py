from database.db import DB
from account import Account, AccountType
from .customerRepo import CustomerRepo
import bcrypt

class AccountRepo:
    def __init__(self):
        self.db = DB()
        self.customer_repo = CustomerRepo()

    def _row_to_account(self, row):
        if not row:
            return None
        return Account(
            account_num=row["account_num"],
            customer=self.customer_repo.get_by_id(row["customer_id"]), 
            # Join to get the whole customer object since
            # Acc obj holds Cust obj and not only cust id
            password=row['password'],
            balance=row["balance"],
            creation_date=row["creation_date"],
            account_type=AccountType(row["account_type"])
        )
    
    def insert_account(self, account: Account):
        password = account.password
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        self.db.cursor.execute("""
            INSERT INTO account (account_num, customer_id, password, balance, account_type, creation_date)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            account.account_num,
            account.customer.customer_id,              
            hashed.decode(),
            account.balance,               
            account.account_type.value,    
            account.creation_date.date()   
        ))

        self.db.commit_query()

    def get_by_acc_num(self, account_num: str):
        self.db.cursor.execute("SELECT * FROM account WHERE account_num = %s", (account_num,))
        row = self.db.cursor.fetchone()
        return self._row_to_account(row)
    
    def get_by_email(self, email: str):
        self.db.cursor.execute("SELECT * FROM account WHERE email = %s", (email,))
        row = self.db.cursor.fetchone() # It retrieves one row from the results of the most recent SQL query.
        return self._row_to_account(row)
    
    def get_all(self):
        self.db.cursor.execute("SELECT * FROM account")
        rows = self.db.cursor.fetchall()
        return [self._row_to_account(r) for r in rows]

    def verify_password(self, plain_password, stored_hashed_password):
        return bcrypt.checkpw(
            plain_password.encode(),
            stored_hashed_password.encode()
        )
    
    def login_account(self, account_num, entered_password):
        self.db.cursor.execute("SELECT * FROM account WHERE account_num = %s", (account_num,))
        row = self.db.cursor.fetchone()
        if not row:
            return None # no such account with that account number
        right_password = row['password'] # fetch the attribute 'password' in the returned row
        result = self.verify_password(entered_password, right_password)
        if result:
            return self._row_to_account(row)
        else: return None
    
    def change_balance(self, type, account, amount):
        operation = None
        if type == "add":
            operation = "+"
        else: operation = "-"

        self.db.cursor.execute(f"UPDATE account SET balance = balance {operation} {amount} WHERE account_num = {account.account_num}")
        self.db.commit_query()