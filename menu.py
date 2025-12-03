# menu.py
from bank import Colors
from account import AccountType
from datetime import datetime, date
import os
import re

banner = """
═════════════════════════════════════════════════════════════════════
  ██████  █████  ██████  ███████ ████████  ██████  ███    ██ ███████ 
 ██      ██   ██ ██   ██ ██         ██    ██    ██ ████   ██ ██      
 ██      ███████ ██████  ███████    ██    ██    ██ ██ ██  ██ █████   
 ██      ██   ██ ██           ██    ██    ██    ██ ██  ██ ██ ██      
  ██████ ██   ██ ██      ███████    ██     ██████  ██   ████ ███████ 

                    CAPSTONE BANK @2025
═════════════════════════════════════════════════════════════════════
"""

class Menu:
    def __init__(self, bank):
        self.bank = bank
        self.msg = None
    
    def print_error(self, text):
        print(f"{Colors.RED}{Colors.BOLD}ERROR: {text}{Colors.RESET}")

    def print_success(self, text):
        print(f"{Colors.GREEN}{Colors.BOLD}SUCCESS: {text}{Colors.RESET}")

    def print_warning(self, text):
        print(f"{Colors.YELLOW}{Colors.BOLD}WARNING: {text}{Colors.RESET}")

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def pending_msg(self):
        if self.msg != None:
            self.print_error(self.msg)
            self.msg = None

    def pause(self):
        input(f"{Colors.CYAN}Press any key to continue...{Colors.RESET}")

    def logged_in_yet(self):
        if self.bank.current_account and self.bank.current_customer:
            return True
        else: return False
    
    def require_login(self): # helper method, this is used for feature that require login
        """Check if user is logged in, show warning if not"""
        if not self.logged_in_yet():
            self.print_warning("You must log in first.")
            self.pause()
            return False
        return True

    def print_menu(self):
        print("0. Exit the program")
        print("1. Login Logout")
        print("2. Create customer/account")
        print("3. Deposit into your account")
        print("4. Withdraw from your account")
        print("5. Transfer")
        print("6. Account statements")
        print("\nPlease choose your option:")
        valid_choice = [0, 1, 2, 3, 4, 5, 6]
        while True:
            choice = input("> ")
            try: 
                choice = int(choice)
                if choice not in valid_choice:
                    print('Please enter a valid option above.')
                    continue
            except: 
                print('Please enter a valid option above.')
                continue
            break
        return choice

    def login_logout_menu(self):
        while True:
            self.clear_screen()
            print(banner)
            self.pending_msg()
            if self.logged_in_yet():
                print("Enter 'logout' to proceed, else type 0 to exit.")
                choice = input('> ').strip().lower()
                if choice == 'logout':
                    self.bank.current_account = None
                    self.bank.current_customer = None
                    self.print_success("Logged out successfully.")
                    self.pause()
                    break
                elif choice == '0':
                    break
                else:
                    self.msg = "Invalid keyword. Try again"
                    continue
            else:
                print("Enter your email to log in (0 to go back):")
                email = input("> ").strip()

                if email == "0":
                    break

                if not email or not isinstance(email, str):
                    self.msg = "Email is empty/invalid"
                    continue
                
                account = None

                for acc in self.bank.account_list:
                    if acc.customer.email == email:
                        account = acc
                        # Will add multiple accounts on 1 email

                if not account:
                    self.msg = "Account is not existed!"
                    continue

                self.bank.current_account = account
                self.bank.current_customer = account.customer
                
                self.print_success(f"Logged in as {account.account_num}")

                self.pause()
                break

    def create_cust_acc_menu(self):
        while True:
            self.clear_screen()
            print(banner)
            self.pending_msg()
            if self.logged_in_yet():
                self.print_warning("You are already logged in. Please sign out to create.")
                self.pause()
                break
            print("You want to create a customer or an account?")
            print("Type c for customer and a for account (0 to Exit)")
            choice = input("> ").strip().lower()
            valid_choice = ['c', 'a', '0']

            if choice not in valid_choice:
                self.msg = "Please enter a valid option."
                continue

            if choice == "c":
                while True:
                    while True:
                        print('Please enter your name (or type 0 to go back): ')
                        name = input("> ").strip()
                        if name == "0":
                            break  # go back to previous menu
                        if name:   # not empty
                            break
                        print("Name cannot be empty!")
                    if name == "0":
                        break

                    while True:
                        print('Please enter your phone number: ')
                        phone = input("> ").strip()

                        if phone:
                            break
                        print("Phone cannot be empty!")

                    while True:
                        print('Please enter your email: ')
                        email = input("> ").strip()

                        regex = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,7}"

                        if re.fullmatch(regex, email):
                            break

                        print("Invalid email format. Please try again.")

                    while True:
                        print('Please enter your address: ')
                        address = input("> ").strip()

                        if address:
                            break
                        print("Address cannot be empty!")

                    # Create the customer
                    try:
                        self.bank.create_customer(name, phone, email, address)
                        print("Customer created successfully!")
                    except Exception as e:
                        print(f"Error: {e}")

                    self.pause()
                    break

            if choice == "a":
                while True:
                    has_account = False
                    if self.bank.current_customer:  # Check if someone is logged in
                        for acc in self.bank.account_list:
                            if acc.customer == self.bank.current_customer:
                                has_account = True
                                break
            
                    if has_account:
                        self.print_warning("Customer already has an account!")
                        self.pause()
                        break  # Exit to main menu

                    self.print_warning("Email must match an existing customer!")
                    print('Please enter your email (or type 0 to go back): ')
                    email = input("> ").strip()

                    # Allow user to go back
                    if email == "0":
                        break
                    
                    # Validation - check if empty
                    if not email:
                        self.print_error("Email cannot be empty.")
                        continue
                    
                    # Check if customer exists
                    customer = self.bank.find_customer_by_email(email)
                    if not customer:
                        self.print_error("Customer not found! Please create a customer first.")
                        continue
                    
                    # Create account
                    try:
                        self.bank.create_account()
                        self.pause()
                        break
                    except Exception as e:
                        self.print_error(f"Error: {e}")

            if choice == "0":
                break

    def deposit_menu(self):
        while True:
            self.clear_screen()
            print(banner)
            self.pending_msg()
            if not self.require_login(): return
            self.bank.current_account.get_balance()
            print("Enter the amount you want to deposit (0 to Exit):")
            amount = input("> ").strip()

            if amount == "0":
                break

            if not amount:
                self.msg = "Amount cannot be empty."
                continue

            try:
                amount = float(amount)
                if amount < 0:
                    self.msg = "Invalid amount, try again"
                    continue

                self.bank.perform_deposit(amount)
            except Exception as e:
                self.print_error(f"Error: {e}")

            self.pause()
            break      

    def withdrawal_menu(self):
        while True:
            self.clear_screen()
            print(banner)
            self.pending_msg()
            if not self.require_login(): return
            self.bank.current_account.get_balance()
            print("Enter the amount you want to withdraw (0 to Exit):")
            amount = input("> ").strip()

            if amount == "0":
                break

            if not amount:
                self.msg = "Amount cannot be empty."
                continue

            try:
                amount = float(amount)
                if amount < 0:
                    self.msg = "Invalid amount, try again"
                    continue
                if amount > self.bank.current_account.balance:
                    self.msg = 'Insufficent balance.'
                    continue

                self.bank.perform_withdraw(amount)
            except Exception as e:
                self.print_error(f"Error: {e}")

            self.pause()
            break

    def transfer_menu(self):
        while True:
            self.clear_screen()
            print(banner)
            self.pending_msg()
            
            if not self.require_login(): return

            # Display current balance
            self.bank.current_account.get_balance()
            
            # Get receiver email
            print("\nEnter receiver's email (0 to Exit):")
            receiver_email = input("> ").strip()
            
            if receiver_email == "0":
                break
            
            # Validate email is not empty
            if not receiver_email:
                self.msg = "Email cannot be empty."
                continue
            
            # Check if trying to transfer to self
            if receiver_email.lower() == self.bank.current_customer.email.lower():
                self.msg = "You cannot transfer to yourself."
                continue
            
            # Find receiver account
            receiver_account = None
            for acc in self.bank.account_list:
                if acc.customer.email == receiver_email.lower():
                    receiver_account = acc
                    break
            
            if not receiver_account:
                self.msg = "Receiver account not found."
                continue
            
            # Display receiver info
            print(f"\n{Colors.CYAN}Receiver: {receiver_account.customer.name}{Colors.RESET}")
            print(f"{Colors.CYAN}Account Number: {receiver_account.account_num}{Colors.RESET}")
            
            # Get transfer amount
            print("\nEnter amount to transfer (0 to cancel):")
            amount = input("> ").strip()
            
            if amount == "0":
                break
            
            # Validate amount
            if not amount:
                self.msg = "Amount cannot be empty."
                continue
            
            try:
                amount = float(amount)  # Use float to allow decimals
                
                if amount <= 0:
                    self.msg = "Amount must be greater than 0."
                    continue
                
                if amount > self.bank.current_account.balance:
                    self.msg = "Insufficient balance."
                    continue
                
                # Confirm transfer
                print(f"\n{Colors.YELLOW}Confirm transfer of ${amount:.2f} to {receiver_account.customer.name}?{Colors.RESET}")
                print("Type 'yes' to confirm or anything else to cancel:")
                confirmation = input("> ").strip().lower()
                
                if confirmation != 'yes':
                    self.print_warning("Transfer cancelled.")
                    self.pause()
                    break
                
                # Perform transfer
                self.bank.perform_transfer(receiver_account, amount)
                
            except ValueError:
                self.msg = "Please enter a valid number."
                continue
            except Exception as e:
                self.print_error(f"Error: {e}")
            
            self.pause()
            break

    def account_statement_menu(self):
        self.clear_screen()
        print(banner)

        if self.logged_in_yet() is False:
            self.print_warning("You must log in first.")
            self.pause()
            return

        match_trans = []
        current_date = datetime.now()  # Use datetime, not date

        for trans in self.bank.transaction_list:
            if trans.sender == self.bank.current_account or trans.receiver == self.bank.current_account:
                # Calculate days difference
                days_diff = (current_date - trans.date).days
                if days_diff <= 7:  # Last 7 days
                    match_trans.append(trans)
        
        if not match_trans:
            self.print_warning("No transactions found in the last 7 days.")
        else:
            self.print_success("All your transactions in the previous 7 days will be displayed.\n")
            for mt in match_trans:
                print("=" * 20)
                print(mt.show_transaction_detail())
                print("=" * 20 + "\n")
        
        self.pause()

    def run(self):
        while True:  # Changed: Added main loop
            self.clear_screen()
            print(banner)
            self.bank.print_current_sate()
            print("-" *25)
            choice = self.print_menu()
            
            match choice:
                case 0:
                    print("Program exited. Thanks for using our service!")
                    break
                case 1:
                    self.login_logout_menu()
                case 2:
                    self.create_cust_acc_menu()
                case 3:
                    self.deposit_menu()
                case 4:
                    self.withdrawal_menu()
                case 5:
                    self.transfer_menu()
                case 6:
                    self.account_statement_menu()
            # Loop continues and shows main menu again