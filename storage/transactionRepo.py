from database.db import DB
from account import Account, AccountType
from transaction import Transaction
from .customerRepo import CustomerRepo
from .accountRepo import AccountRepo
from datetime import datetime, timedelta, date

class TransactionRepo:
    def __init__(self, db):
        self.db = db
        self.account_repo = AccountRepo(db)

    def _row_to_transaction(self, row):
        if not row:
            return None
        return Transaction(
            transaction_id=row["transaction_id"],
            trans_type=row['trans_type'],
            sender=row["sender_num"],
            receiver=row["receiver_num"],
            amount=row["amount"],
            description=row['description'],
            date=row["date"]
        )
    
    def insert_transaction(self, transaction: Transaction):
        self.db.cursor.execute("""
            INSERT INTO transaction (trans_type, sender_num, receiver_num, amount, description, date)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            transaction.trans_type,
            transaction.sender,
            transaction.receiver,
            transaction.amount,
            transaction.description,
            transaction.date.date()
        ))

        self.db.commit_query()
    
    def get_trans_by_id(self, id: str):
        self.db.cursor.execute("SELECT * FROM transaction WHERE transaction_id = %s", (id,))
        row = self.db.cursor.fetchone()
        return self._row_to_transaction(row)
    
    def get_trans_for_interval(self, account_num, interval: int):
        current_date = date.today()
        delta_interval = timedelta(days=interval)
        past_date = current_date - delta_interval

        self.db.cursor.execute(
            f"""
            SELECT *
            FROM transaction
            WHERE (sender_num = {account_num} OR receiver_num = {account_num})
            AND date BETWEEN '{past_date}' AND '{current_date}'
            ORDER BY date DESC
            """
        )

        rows = self.db.cursor.fetchall()
        if not rows:
            return "No transactions made in the above time."
        acc_statements = []
        for row in rows:
            trans_obj = self._row_to_transaction(row)
            acc_statements.append(trans_obj)
        
        return acc_statements
        