import json
import datetime
from customer import Customer
from account import Account, AccountType
from transaction import Transaction

class Storage:
    def __init__(self, filename='bank_data.json'):
        self.filename = filename
    
    def save_bank_data(self, bank):
        """Save all bank data to JSON file"""
        data = {
            'customers': [self._customer_to_dict(customer) for customer in bank.customer_list],
            'accounts': [self._account_to_dict(account) for account in bank.account_list],
            'transactions': [self._transaction_to_dict(transaction) for transaction in bank.transaction_list]
        }
        
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"Data saved to {self.filename}")
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False
    
    def load_bank_data(self, bank):
        """Load all bank data from JSON file"""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
            
            # Clear existing data
            bank.customer_list.clear()
            bank.account_list.clear()
            bank.transaction_list.clear()
            
            # Load customers
            for cust_data in data.get('customers', []):
                customer = self._dict_to_customer(cust_data)
                bank.customer_list.append(customer)
            
            # Load accounts
            for acc_data in data.get('accounts', []):
                account = self._dict_to_account(acc_data, bank)
                if account:
                    bank.account_list.append(account)
            
            # Load transactions
            for trans_data in data.get('transactions', []):
                transaction = self._dict_to_transaction(trans_data, bank)
                if transaction:
                    bank.transaction_list.append(transaction)
            
            print(f"Data loaded from {self.filename}")
            return True
        except FileNotFoundError:
            print(f"{self.filename} not found. Starting with empty bank.")
            return False
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    # NEW: Incremental update methods
    def append_customer(self, customer):
        """Add a new customer to the JSON file"""
        try:
            # Read existing data
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
            except FileNotFoundError:
                data = {'customers': [], 'accounts': [], 'transactions': []}
            
            # Append new customer
            data['customers'].append(self._customer_to_dict(customer))
            
            # Write back
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error appending customer: {e}")
            return False
    
    def append_account(self, account):
        """Add a new account to the JSON file"""
        try:
            # Read existing data
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
            except FileNotFoundError:
                data = {'customers': [], 'accounts': [], 'transactions': []}
            
            # Append new account
            data['accounts'].append(self._account_to_dict(account))
            
            # Write back
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error appending account: {e}")
            return False
    
    def append_transaction(self, transaction):
        """Add a new transaction to the JSON file"""
        try:
            # Read existing data
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
            except FileNotFoundError:
                data = {'customers': [], 'accounts': [], 'transactions': []}
            
            # Append new transaction
            data['transactions'].append(self._transaction_to_dict(transaction))
            
            # Write back
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error appending transaction: {e}")
            return False
    
    def update_account(self, account):
        """Update an existing account in the JSON file"""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
            
            # Find and update the account
            account_num = str(account.account_num)
            for i, acc_data in enumerate(data['accounts']):
                if acc_data['account_num'] == account_num:
                    data['accounts'][i] = self._account_to_dict(account)
                    break
            
            # Write back
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error updating account: {e}")
            return False
    
    def update_customer(self, customer):
        """Update an existing customer in the JSON file"""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
            
            # Find and update the customer
            email = customer.email
            for i, cust_data in enumerate(data['customers']):
                if cust_data['email'] == email:
                    data['customers'][i] = self._customer_to_dict(customer)
                    break
            
            # Write back
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error updating customer: {e}")
            return False
    
    # Helper methods to convert objects to dictionaries
    def _customer_to_dict(self, customer):
        return {
            'name': customer.name,
            'phone': customer.phone,
            'email': customer.email,
            'address': customer.address
        }
    
    def _account_to_dict(self, account):
        return {
            'account_num': str(account.account_num),
            'customer_email': account.customer.email,
            'balance': account.balance,
            'account_type': account.account_type.value,
            'creation_date': account.creation_date.isoformat()
        }
    
    def _transaction_to_dict(self, transaction):
        return {
            'transaction_id': str(transaction.transaction_id),
            'sender_account': str(transaction.sender.account_num) if transaction.sender else None,
            'receiver_account': str(transaction.receiver.account_num) if transaction.receiver else None,
            'amount': transaction.amount,
            'description': transaction.description,
            'date': transaction.date.isoformat()
        }
    
    # Helper methods to convert dictionaries to objects
    def _dict_to_customer(self, data):
        return Customer(
            data['name'],
            data['phone'],
            data['email'],
            data['address']
        )
    
    def _dict_to_account(self, data, bank):
        customer = bank.find_customer_by_email(data['customer_email'])
        if not customer:
            print(f"Warning: Customer {data['customer_email']} not found for account {data['account_num']}")
            return None
        
        return Account(
            data['account_num'],
            customer,
            data['balance'],
            datetime.datetime.fromisoformat(data['creation_date']),
            AccountType(data['account_type'])
        )
    
    def _dict_to_transaction(self, data, bank):
        sender = bank.find_account_by_number(data['sender_account']) if data['sender_account'] else None
        receiver = bank.find_account_by_number(data['receiver_account']) if data['receiver_account'] else None
        
        return Transaction(
            data['transaction_id'],
            sender,
            receiver,
            data['amount'],
            data['description'],
            datetime.datetime.fromisoformat(data['date'])
        )