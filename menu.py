# menu.py
from bank import Bank, Colors
from account import AccountType
import os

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

    def print_menu(self):
        print("0. Exit the program")
        print("1. Login into account")
        print("2. Create customer/account")
        print("3. Deposit into your account")
        print("4. Withdraw from your account")
        print("5. History of transaction")
        print("\nPlease choose your option:")
        valid_choice = [0, 1, 2, 3, 4, 5]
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

    def login_menu(self):
        while True:
            self.clear_screen()
            print(banner)
            self.pending_msg()
            self.print_warning("If you do not have an account, please exit and choose option 2.")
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
            print("You want to create a customer or an account?")
            print("Type c for customer and a for account (0 to Exit)")
            choice = input("> ").strip().lower()
            valid_choice = ['c', 'a', '0']

            if choice not in valid_choice:
                self.msg = "Please enter a valid option."
                continue
            
            if choice == "c":
                while True:
                    self.print_warning("All fields must be filled in !")
                    print('Please enter your name (or type 0 to go back): ')
                    name = input("> ").strip()
                    
                    # Allow user to go back
                    if name == "0":
                        break
                    
                    print('Please enter your phone number: ')
                    phone = input("> ").strip()
                    print('Please enter your email: ')
                    email = input("> ").strip()
                    print('Please enter your address: ')
                    address = input("> ").strip()

                    # Validation
                    if not all([name, phone, email, address]):
                        self.print_error("Please fill all the fields.")
                        continue
                    
                    # Create customer
                    try:
                        self.bank.create_customer(name, phone, email, address)
                        self.print_success("Customer created successfully!")
                    except Exception as e:
                        self.print_error(f"Error: {e}")
                    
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
            self.bank.current_account.get_balance()
            print("Enter the amount you want to deposit (0 to Exit):")
            amount = input("> ").strip()

            if amount == "0":
                break

            if not amount:
                self.msg = "Amount cannot be empty."
                continue

            try:
                amount = int(amount)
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
            self.bank.current_account.get_balance()
            print("Enter the amount you want to withdraw (0 to Exit):")
            amount = input("> ").strip()

            if amount == "0":
                break

            if not amount:
                self.msg = "Amount cannot be empty."
                continue

            try:
                amount = int(amount)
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
                    self.login_menu()
                case 2:
                    self.create_cust_acc_menu()
                case 3:
                    self.deposit_menu()
                case 4:
                    self.withdrawal_menu()
                case 5:
                    pass
            # Loop continues and shows main menu again