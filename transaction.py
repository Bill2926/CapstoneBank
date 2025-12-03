from customer import Customer
from account import Account

class Transaction:
    def __init__(self, transaction_id, sender, receiver, amount, description, date):
        # Check attributes
        # if not isinstance(sender, Account) and not isinstance(receiver, Account):
        #     raise TypeError("Invalid account instances.")
        
        if not isinstance(amount, (int,float)):
            raise TypeError("Invalid amount.")

        self.transaction_id = transaction_id
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.description = description
        self.date = date
    
    def show_transaction_detail(self):
        # Handle None values for sender/receiver
        sender_info = f"{self.sender.account_num} ({self.sender.customer.name})" if self.sender else "CASH/DEPOSIT"
        receiver_info = f"{self.receiver.account_num} ({self.receiver.customer.name})" if self.receiver else "CASH/WITHDRAWAL"
        
        return (
            f"Transaction ID: {self.transaction_id}\n"
            f"Sender: {sender_info}\n"
            f"Receiver: {receiver_info}\n"
            f"Amount: ${self.amount}\n"
            f"Description: {self.description}\n"
            f"Date: {self.date}"
        )