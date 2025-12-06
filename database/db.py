import mysql.connector

class DB:
    def __init__(self):
        # Create connection to the db
        self.conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "",
            database = "capstone_bank_py"
        )

        # Create Cursor
        # A cursor is an object that acts like a control handle to perform operations on the database connection.
        self.cursor = self.conn.cursor(dictionary=True)
        print("Connected to XAMPP MySQL server!")
    
    def commit_query(self):
        self.conn.commit()
    
    def close(self):
        self.cursor.close()
        self.conn.close()

db = DB()
# db.cursor.execute('''
# CREATE TABLE IF NOT EXISTS account (
#     account_num VARCHAR(50) PRIMARY KEY,
#     customer_id CHAR(36) NOT NULL,
#     password CHAR(255) NOT NULL,
#     balance DECIMAL(15,2) NOT NULL DEFAULT 0.00,
#     creation_date DATE NOT NULL,
#     account_type ENUM('Silver', 'Gold', 'Platinum') NOT NULL DEFAULT 'Silver',

#     FOREIGN KEY (customer_id)
#         REFERENCES customer(cust_id)
#         ON DELETE CASCADE
#         ON UPDATE CASCADE
# );''')

# db.cursor.execute('''
# CREATE TABLE IF NOT EXISTS transaction (
#     transaction_id CHAR(36) PRIMARY KEY,
#     trans_type ENUM('DEPOSIT', 'WITHDRAW', 'TRANSFER'),
#     sender_num CHAR(36) NOT NULL,
#     receiver_num CHAR(36),
#     amount DECIMAL(15,2) NOT NULL,
#     description VARCHAR(255),
#     date DATE NOT NULL,

#     FOREIGN KEY (sender_num)
#         REFERENCES account(account_num)
#         ON DELETE CASCADE
#         ON UPDATE CASCADE,

#     FOREIGN KEY (receiver_num)
#         REFERENCES account(account_num)
#         ON DELETE CASCADE
#         ON UPDATE CASCADE
# );''')

db.commit_query()
db.close()