from customer import Customer
from account import Account

class Transaction:
    def __init__(self, trans_type, sender, receiver, amount, description, date, transaction_id=None):
        self.transaction_id = transaction_id
        self.trans_type = trans_type
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.description = description
        self.date = date
    
    def show_transaction_detail(self):
        # Handle None values for sender/receiver
        sender_info = f"{self.sender}" if self.sender else "NONE"
        receiver_info = f"{self.receiver}" if self.receiver else "NONE"
        
        return (
            f"Transaction ID: {self.transaction_id}\n"
            f"Transaction type: {self.trans_type}\n"
            f"Sender: {sender_info}\n"
            f"Receiver: {receiver_info}\n"
            f"Amount: ${self.amount}\n"
            f"Description: {self.description}\n"
            f"Date: {self.date}"
        )