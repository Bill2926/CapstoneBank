import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__))) # Just for testing
from database.db import DB # Import from other folder
from customer import Customer

class CustomerRepo:
    def __init__(self, db):
        self.db = db

    def _row_to_customer(self, row):
        if not row:
            return None
        return Customer(
            customer_id=row["customer_id"],
            name=row["name"],
            phone=row["phone"],
            email=row["email"],
            address=row["address"]
        )
    
    def insert_cust(self, customer: Customer):
        self.db.cursor.execute("""
            INSERT INTO customer (name, phone, email, address)
            VALUES (%s, %s, %s, %s)
        """, (
            customer.name,
            customer.phone,
            customer.email,
            customer.address
        ))

        self.db.commit_query()

    def get_by_id(self, customer_id: str):
        self.db.cursor.execute("SELECT * FROM customer WHERE customer_id = %s", (customer_id,))
        row = self.db.cursor.fetchone()
        return self._row_to_customer(row)
    
    def get_by_email(self, email: str):
        self.db.cursor.execute("SELECT * FROM customer WHERE email = %s", (email,))
        row = self.db.cursor.fetchone() # It retrieves one row from the results of the most recent SQL query.
        return self._row_to_customer(row)

    def get_by_phone_num(self, phonenum: str):
        self.db.cursor.execute("SELECT * FROM customer WHERE phone = %s", (phonenum,))
        row = self.db.cursor.fetchone()
        return self._row_to_customer(row)
    
    def get_all(self):
        self.db.cursor.execute("SELECT * FROM customer")
        rows = self.db.cursor.fetchall()
        return [self._row_to_customer(r) for r in rows]