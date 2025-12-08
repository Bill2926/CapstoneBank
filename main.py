# main.py
from bank import Bank
# from menu import Menu
from bank_UI import BankUI
import os

os.system('')  # This enables ANSI colors in Windows CMD

def main():
    bank = Bank()
    # # bank.load_data()
    # menu = Menu(bank)
    # menu.run()

    App = BankUI(bank)
    App.mainloop()

if __name__ == "__main__":
    main()