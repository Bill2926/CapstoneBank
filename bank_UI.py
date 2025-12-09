from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox, ttk
from account import AccountType
from datetime import datetime, date
from decimal import Decimal

class BankUI(Tk):
    def __init__(self, bank): # add bank later
        # Initialize the window using the parent class, which is Tkinter
        super().__init__()
        self.bank = bank
        self.geometry("450x600")
        self.resizable(False, False)
        self.title("CAPSTONE BANK APP")
        icon = PhotoImage(file="media/window_icon.png")
        self.iconphoto(True, icon)
        self.config(background="#3256a2")
        self.login_hello_screen()


    def login_hello_screen(self):
        self.set_top_screen()

        upper_login_frame = Frame(background="#3256a2", pady = 20)
        upper_login_frame.pack()

        # Logic
        def login_clicked():
            account_num = self.account_num_entry.get()
            password = self.password_entry.get()
            acc = self.bank.account_repo.login_account(account_num, password)
            if not acc:
                self.message_box('e', 'Wrong account or password')
                return
            self.bank.current_account = acc
            self.message_box("s", f"Logged in successfully to {account_num}")
            self.main_menu_screen()

        # Label widget to hold text/image and display them
        Label( 
            upper_login_frame,
            text = "Welcome!",
            font = ("Arial", 15),
            fg = "white",
            bg = "#3256a2",
        ).pack()
        Label(
            upper_login_frame, 
            text = "CAPSTONEBANK",
            font = ("Arial", 35, "bold"),
            fg = "white",
            bg = "#3256a2",
            image = self.main_bank_logo,
            compound='bottom'
        ).pack()
        Label(
            upper_login_frame, 
            text = "Secure. Smart. Seamless.",
            font = ("Arial", 10),
            fg = "white",
            bg = "#3256a2"
        ).pack()
        upper_login_frame.pack() # Put to the top center of window

        login_form_frame = Frame(background="#3256a2", pady = 20)
        login_form_frame.pack()

        Label(login_form_frame, text="Account number:", bg="#3256a2", fg="white").grid(row=0, column=0)
        self.account_num_entry = Entry(login_form_frame, font=("Arial", 14))
        self.account_num_entry.grid(row=0, column=1)

        Label(login_form_frame, text="Password:", bg="#3256a2", fg="white").grid(row=1, column=0)
        self.password_entry = Entry(login_form_frame, font=("Arial", 14), show="*")
        self.password_entry.grid(row=1, column=1, pady=(10, 15))

        Button(login_form_frame, text="Login", font=("Arial", 12, "bold"), bg="white", fg="#3256a2",
            command=login_clicked).grid(row=2, column=0, columnspan=2)
        
        Button(login_form_frame, text="Create customer profile", font=("Arial", 12, "bold"), bg="white", fg="#3256a2",
            command=self.create_cust_screen).grid(row=3, column=0, columnspan=2, pady=10)
        
        Button(login_form_frame, text="Create account", font=("Arial", 12, "bold"), bg="white", fg="#3256a2",
        command=self.create_acc_screen).grid(row=4, column=0, columnspan=2)


    def create_cust_screen(self):
        self.set_top_screen()

        upper_frame = Frame(self, background="#3256a2", pady=20)
        upper_frame.pack()
        Label(
            upper_frame,
            text="Create Customer Profile",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#3256a2",
        ).pack()

        Label(
            upper_frame,
            text="Then you can proceed to create account",
            font=("Arial", 11),
            fg="white",
            bg="#3256a2",
        ).pack(pady=(5, 10))

        Label(
            upper_frame,
            image=self.main_bank_logo,
            bg="#3256a2"
        ).pack()

        form_frame = Frame(self, background="#3256a2", pady=10)
        form_frame.pack(padx=10, pady=10)

        Label(form_frame, text="Full name:", bg="#3256a2", fg="white").grid(row=0, column=0, sticky="e", pady=3)
        self.create_cust_name_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.create_cust_name_entry.grid(row=0, column=1, pady=3)

        Label(form_frame, text="Phone:", bg="#3256a2", fg="white").grid(row=1, column=0, sticky="e", pady=3)
        self.create_cust_phone_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.create_cust_phone_entry.grid(row=1, column=1, pady=3)

        Label(form_frame, text="Email:", bg="#3256a2", fg="white").grid(row=2, column=0, sticky="e", pady=3)
        self.create_cust_email_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.create_cust_email_entry.grid(row=2, column=1, pady=3)

        Label(form_frame, text="Address:", bg="#3256a2", fg="white").grid(row=3, column=0, sticky="e", pady=3)
        self.create_cust_address_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.create_cust_address_entry.grid(row=3, column=1, pady=3)

        def submit_create_cust():
            name = self.create_cust_name_entry.get().strip()
            phone = self.create_cust_phone_entry.get().strip()
            email = self.create_cust_email_entry.get().strip()
            add = self.create_cust_address_entry.get().strip()

            if not name or not phone or not email or not add:
                self.message_box("e", "Please fill in all fields.")
                return
            
            try: 
                self.bank.create_customer(name, phone, email, add)
                self.message_box("s", f"Welcome to our bank {name}")
                self.create_acc_screen()
            # ValueError means the input is wrong in Python
            except ValueError as err:
                self.message_box("e", str(err))
            except TypeError as err:
                self.message_box("e", str(err))

        button_frame = Frame(self, bg="#3256a2", pady=10)
        button_frame.pack()

        Button(
            button_frame,
            text="Create customer",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=submit_create_cust
        ).grid(row=0, column=0, padx=10, pady=5)

        Button(
            button_frame,
            text="Back to login",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=self.login_hello_screen
        ).grid(row=1, column=0, padx=10, pady=5)
    

    def create_acc_screen(self):
        self.set_top_screen()
        upper_frame = Frame(self, background="#3256a2", pady=20)
        upper_frame.pack()

        Label(
            upper_frame,
            text="Create Account",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#3256a2",
        ).pack()

        Label(
            upper_frame,
            text="You must have a customer profile first",
            font=("Arial", 11),
            fg="white",
            bg="#3256a2",
        ).pack(pady=(5, 10))

        Label(
            upper_frame,
            image=self.main_bank_logo,
            bg="#3256a2"
        ).pack()

        form_frame = Frame(self, background="#3256a2", pady=10)
        form_frame.pack(padx=10, pady=10)

        Label(form_frame, text="Email:", bg="#3256a2", fg="white").grid(row=0, column=0, sticky="e", pady=3)
        self.create_acc_email_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.create_acc_email_entry.grid(row=0, column=1, pady=3)

        Label(form_frame, text="Password:", bg="#3256a2", fg="white").grid(row=1, column=0, sticky="e", pady=3)
        self.create_acc_pwd_entry = Entry(form_frame, font=("Arial", 14), width=25, show="*")
        self.create_acc_pwd_entry.grid(row=1, column=1, pady=3)

        Label(form_frame, text="Retype password:", bg="#3256a2", fg="white").grid(row=2, column=0, sticky="e", pady=3)
        self.create_acc_confirm_pwd_entry = Entry(form_frame, font=("Arial", 14), width=25, show="*")
        self.create_acc_confirm_pwd_entry.grid(row=2, column=1, pady=3)

        def submit_create_acc():
            email = self.create_acc_email_entry.get().strip()
            pwd = self.create_acc_pwd_entry.get()
            pwd_confirm = self.create_acc_confirm_pwd_entry.get()

            if not email or not pwd or not pwd_confirm:
                self.message_box("e", "Please type in your password.")
                return

            if pwd != pwd_confirm:
                self.message_box("e", "Passwords do not match.")
                return
            
            customer = self.bank.customer_repo.get_by_email(email)
            if not customer:
                self.message_box("e", "No customer found with this email.")
                return
            
            new_acc = self.bank.create_account(customer, pwd)
            self.message_box('s', new_acc.show_account_info())
            self.main_menu_screen()

        def back_to_login():
            self.login_hello_screen()

        button_frame = Frame(self, bg="#3256a2", pady=10)
        button_frame.pack()

        Button(
            button_frame,
            text="Create account",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=submit_create_acc
        ).grid(row=0, column=0, padx=10, pady=5)

        Button(
            button_frame,
            text="Back to login",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=back_to_login
        ).grid(row=1, column=1, padx=10, pady=5)
    

    def deposit_screen(self, acc):
        self.set_top_screen()

        screen_frame = Frame(self, background='#3256a2', pady=20)
        screen_frame.pack(fill="x")

        deposit_logo = Image.open("media/deposit.png")
        deposit_logo = deposit_logo.resize((80, 80), Image.LANCZOS)
        self.deposit_logo = ImageTk.PhotoImage(deposit_logo)

        Label(
            screen_frame,
            text="Deposit into your Account",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#3256a2",
        ).pack()

        Label(
            screen_frame,
            text="Your path to prosperity begins here.",
            font=("Arial", 11),
            fg="white",
            bg="#3256a2",
        ).pack(pady=(5, 10))

        Label(
            screen_frame,
            image=self.deposit_logo,
            bg="#3256a2"
        ).pack()

        customer = acc.customer.name
        acc_num = acc.account_num
        balance = self.bank.fetch_balance()

        info_card = Frame(self, bg="white", bd=2, relief="groove", padx=12, pady=10)
        info_card.pack(padx=18, pady=8, fill="x")

        Label(
            info_card,
            text=f"Customer: {customer}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Account number: {acc_num}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Balance: {balance} $",
            font=("Arial", 11, "bold"),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x", pady=(5, 0))
    
        form_frame = Frame(self, background="#3256a2", pady=10)
        form_frame.pack(padx=10, pady=10)

        Label(form_frame, text="Amount:", bg="#3256a2", fg="white").grid(row=0, column=0, sticky="e", pady=3)
        self.deposit_amount_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.deposit_amount_entry.grid(row=0, column=1, pady=3)

        Label(form_frame, text="Description:", bg="#3256a2", fg="white").grid(row=1, column=0, sticky="e", pady=3)
        self.deposit_desc_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.deposit_desc_entry.grid(row=1, column=1, pady=3)

        # Label(form_frame, text="Retype passcode in the future:", bg="#3256a2", fg="white").grid(row=2, column=0, sticky="e", pady=3)
        # self.create_acc_confirm_pwd_entry = Entry(form_frame, font=("Arial", 14), width=25, show="*")
        # self.create_acc_confirm_pwd_entry.grid(row=2, column=1, pady=3)

        def submit_deposit():
            amount = self.deposit_amount_entry.get().strip()
            desc = self.deposit_desc_entry.get().strip()

            try:
                self.bank.perform_deposit(amount, desc)

            except ValueError as err:
                self.message_box("e", str(err))
                return

            except Exception as err:
                print(repr(err))  # watch your console!
                self.message_box("e", f"Unexpected error during deposit:\n{err}")
                return

            self.message_box("s", "Successfully deposited\nThank you for using our service!")
            self.main_menu_screen()

        
        button_frame = Frame(self, bg="#3256a2", pady=10)
        button_frame.pack()

        Button(
            button_frame,
            text="Deposit",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=submit_deposit
        ).grid(row=0, column=0, padx=10)

        Button(
            button_frame,
            text="Back to Main Menu",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=self.back_to_main_menu
        ).grid(row=1, column=0, padx=10, pady=(10, 0))

    
    def withdraw_screen(self, acc):
        self.set_top_screen()

        screen_frame = Frame(self, background='#3256a2', pady=20)
        screen_frame.pack(fill="x")

        withdraw_logo = Image.open("media/withdraw.png")
        withdraw_logo = withdraw_logo.resize((80, 80), Image.LANCZOS)
        self.withdraw_logo = ImageTk.PhotoImage(withdraw_logo)

        Label(
            screen_frame,
            text="Withdraw from your Account",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#3256a2",
        ).pack()

        Label(
            screen_frame,
            text="Your financial freedom starts here.",
            font=("Arial", 11),
            fg="white",
            bg="#3256a2",
        ).pack(pady=(5, 10))

        Label(
            screen_frame,
            image=self.withdraw_logo,
            bg="#3256a2"
        ).pack()

        customer = acc.customer.name
        acc_num = acc.account_num
        balance = self.bank.fetch_balance()

        # Info card
        info_card = Frame(self, bg="white", bd=2, relief="groove", padx=12, pady=10)
        info_card.pack(padx=18, pady=8, fill="x")

        Label(
            info_card,
            text=f"Customer: {customer}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Account number: {acc_num}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Balance: {balance} $",
            font=("Arial", 11, "bold"),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x", pady=(5, 0))

        # FORM FRAME
        form_frame = Frame(self, background="#3256a2", pady=10)
        form_frame.pack(padx=10, pady=10)

        Label(form_frame, text="Amount:", bg="#3256a2", fg="white").grid(row=0, column=0, sticky="e", pady=3)
        self.withdraw_amount_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.withdraw_amount_entry.grid(row=0, column=1, pady=3)

        Label(form_frame, text="Description:", bg="#3256a2", fg="white").grid(row=1, column=0, sticky="e", pady=3)
        self.withdraw_desc_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.withdraw_desc_entry.grid(row=1, column=1, pady=3)

        def submit_withdraw():
            amount = self.withdraw_amount_entry.get().strip()
            desc = self.withdraw_desc_entry.get().strip()

            try:
                self.bank.perform_withdraw(amount, desc)

            except ValueError as err:
                self.message_box("e", str(err))
                return

            except Exception as err:
                print(repr(err))
                self.message_box("e", f"Unexpected error during withdrawal:\n{err}")
                return

            self.message_box("s", "Withdrawal successful!\nThank you for using our service!")
            self.main_menu_screen()

        # BUTTON
        button_frame = Frame(self, bg="#3256a2", pady=10)
        button_frame.pack()

        Button(
            button_frame,
            text="Withdraw",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=submit_withdraw
        ).grid(row=0, column=0, padx=10)

        Button(
            button_frame,
            text="Back to Main Menu",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=self.back_to_main_menu
        ).grid(row=1, column=0, padx=10, pady=(10, 0))
    

    def transfer_screen(self, acc):
        self.set_top_screen()

        screen_frame = Frame(self, background="#3256a2", pady=20)
        screen_frame.pack(fill="x")

        transfer_logo = Image.open("media/transfer.png")
        transfer_logo = transfer_logo.resize((80, 80), Image.LANCZOS)
        self.transfer_logo = ImageTk.PhotoImage(transfer_logo)

        Label(
            screen_frame,
            text="Transfer Funds",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#3256a2",
        ).pack()

        Label(
            screen_frame,
            text="Securely send money to another account.",
            font=("Arial", 11),
            fg="white",
            bg="#3256a2",
        ).pack(pady=(5, 10))

        Label(
            screen_frame,
            image=self.transfer_logo,
            bg="#3256a2"
        ).pack()

        customer = acc.customer.name
        acc_num = acc.account_num
        balance = self.bank.fetch_balance()

        # Info Card
        info_card = Frame(self, bg="white", bd=2, relief="groove", padx=12, pady=10)
        info_card.pack(padx=18, pady=8, fill="x")

        Label(
            info_card,
            text=f"Customer: {customer}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Account number: {acc_num}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Balance: {balance} $",
            font=("Arial", 11, "bold"),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x", pady=(5, 0))

        form_frame = Frame(self, background="#3256a2", pady=10)
        form_frame.pack(padx=10, pady=10)

        Label(form_frame, text="Destination Acc:", bg="#3256a2", fg="white").grid(row=0, column=0, sticky="e", pady=3)
        self.transfer_target_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.transfer_target_entry.grid(row=0, column=1, pady=3)

        Label(form_frame, text="Amount:", bg="#3256a2", fg="white").grid(row=1, column=0, sticky="e", pady=3)
        self.transfer_amount_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.transfer_amount_entry.grid(row=1, column=1, pady=3)

        Label(form_frame, text="Description:", bg="#3256a2", fg="white").grid(row=2, column=0, sticky="e", pady=3)
        self.transfer_desc_entry = Entry(form_frame, font=("Arial", 14), width=25)
        self.transfer_desc_entry.grid(row=2, column=1, pady=3)

        def submit_transfer():
            target_acc = self.transfer_target_entry.get().strip()
            target_acc = self.bank.account_repo.get_by_acc_num(target_acc)
            if not target_acc:
                self.message_box("e", "No account found.")
                return
            amount = self.transfer_amount_entry.get().strip()
            desc = self.transfer_desc_entry.get().strip()

            try:
                self.bank.perform_transfer(target_acc, amount, desc)

            except ValueError as err:
                self.message_box("e", str(err))
                return

            except Exception as err:
                print(repr(err))
                self.message_box("e", f"Unexpected error during transfer:\n{err}")
                return

            self.message_box("s", "Transfer successful!\nThank you for using our service!")
            self.main_menu_screen()

        # Button
        button_frame = Frame(self, bg="#3256a2", pady=10)
        button_frame.pack()

        Button(
            button_frame,
            text="Transfer",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=submit_transfer
        ).grid(row=0, column=0, padx=10)

        Button(
            button_frame,
            text="Back to Main Menu",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=self.back_to_main_menu
        ).grid(row=1, column=0, padx=10, pady=(10, 0))


    def account_statements_screen(self, acc):
        self.set_top_screen()

        main_frame = Frame(self, bg="#3256a2", pady=10)
        main_frame.pack()

        Label(
            main_frame,
            text="We will display transactions of the last 7 days.",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2"
        ).pack()

        table_scroll_bar = ttk.Scrollbar(main_frame)
        table_scroll_bar.pack(fill='y', side='right')

        table_tree_view = ttk.Treeview(
            main_frame,
            columns=(
                "ID",
                "Type",
                "Sender",
                "Receiver",
                "Amount",
                "Description",
                "Date"
            ),
            show="headings",
            yscrollcommand=table_scroll_bar.set
        )

        table_tree_view.pack(fill="both", expand=True)
        self.geometry("") # Auto resize window to fit content
        table_scroll_bar.config(command=table_tree_view.yview)

        table_tree_view.heading("ID", text="ID")
        table_tree_view.heading("Type", text="Type")
        table_tree_view.heading("Sender", text="Sender")
        table_tree_view.heading("Receiver", text="Receiver")
        table_tree_view.heading("Amount", text="Amount")
        table_tree_view.heading("Description", text="Description")
        table_tree_view.heading("Date", text="Date")

        acc_trans_interval = self.bank.transaction_repo.get_trans_for_interval(acc.account_num, 7)
        if acc_trans_interval:
            for trans in acc_trans_interval:
                table_tree_view.insert("", "end", values=(
                    trans.transaction_id,
                    trans.trans_type,
                    trans.sender,
                    trans.receiver,
                    trans.amount,
                    trans.description,
                    trans.date
                ))
        else:
            self.message_box("w", 'There is no transaction made in the last 7 days.')
            self.main_menu_screen()
        
        Button(
            main_frame,
            text="Back to Main Menu",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#3256a2",
            command=self.back_to_main_menu
        ).pack(padx=10, pady=(10, 0))


    def main_menu_screen(self):
        for widget in self.winfo_children():
            widget.destroy()
        
        acc = self.bank.current_account
        customer = acc.customer.name
        acc_num = acc.account_num
        account_type = acc.account_type.value
        balance = self.bank.fetch_balance()

        self.config(background="#3256a2")

        # 2. Header + customer info placeholder
        header_frame = Frame(self, bg="#3256a2", pady=20)
        header_frame.pack(fill="x")

        Label(
            header_frame,
            text="CAPSTONE BANK APP",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#3256a2"
        ).pack(pady=(5, 5))

        info_card = Frame(self, bg="white", bd=2, relief="groove", padx=12, pady=10)
        info_card.pack(padx=20, pady=10, fill="x")

        Label(
            info_card,
            text=f"Customer: {customer}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Account number: {acc_num}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Account type: {account_type}",
            font=("Arial", 11),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x")

        Label(
            info_card,
            text=f"Balance: {balance} $",
            font=("Arial", 11, "bold"),
            fg="#3256a2",
            bg="white",
            anchor="w"
        ).pack(fill="x", pady=(5, 0))

        menu_frame = Frame(self, bg="#3256a2", pady=10)
        menu_frame.pack(expand=True)

        menu_items = [
            "Exit the program",
            "Logout",
            "Deposit",
            "Withdraw",
            "Transfer",
            "Account statements",
            "About Capstone Bank"
        ]

        for index, text in enumerate(menu_items):
            row = index // 2   # 2 columns
            col = index % 2

            card = Frame(
                menu_frame,
                bg="white",
                bd=2,
                relief="groove",
                padx=10,
                pady=10
            )
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")

            btn = Button(
                card,
                text=text,
                font=("Arial", 11, "bold"),
                bg="white",
                fg="#3256a2",
                bd=0,
                command=lambda t=text: self.handle_menu_action(t, acc)
            )
            btn.pack()

        # make the grid expand nicely
        for i in range(4):  # up to 4 rows
            menu_frame.grid_rowconfigure(i, weight=1)
        for j in range(2):  # 2 columns
            menu_frame.grid_columnconfigure(j, weight=1)


    def handle_menu_action(self, action, acc):
            if action == "Exit the program":
                if messagebox.askyesno(title="Quit", message="Do you really want to quit?") == True:
                    self.destroy()
                else: return

            elif action == "Logout":
                if messagebox.askyesno(title="Log Out", message="Logging out?") == True:
                    self.bank.current_account = None
                    self.bank.current_customer = None
                    self.login_hello_screen()
                else: return

            elif action == "Deposit":
                self.deposit_screen(acc)

            elif action == "Withdraw":
                self.withdraw_screen(acc)

            elif action == "Transfer":
                self.transfer_screen(acc)

            elif action == "Account statements":
                self.account_statements_screen(acc)

            elif action == "About Capstone Bank":
                self.message_box("s", "Capstone Bank App Version 1.0\nMade by Nguyen Duc Manh\nFuture AI Engineer")


    def message_box(self, type, msg):
        if type == "e":
            messagebox.showerror(title="ERROR!", message=msg)
        elif type == 'w':
            messagebox.showwarning(title="WARNING", message=msg)
        elif type == 's':
            messagebox.showinfo(title="SUCCESSFUL", message=msg)

    
    def set_top_screen(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.config(background="#3256a2")
        main_bank_logo = Image.open("media/bank_logo.png")
        main_bank_logo = main_bank_logo.resize((100, 100), Image.LANCZOS)
        self.main_bank_logo = ImageTk.PhotoImage(main_bank_logo)
    
    def back_to_main_menu(self):
        self.main_menu_screen()