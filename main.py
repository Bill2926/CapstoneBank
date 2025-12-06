# main.py
from bank import Bank
from menu import Menu
import os

os.system('')  # This enables ANSI colors in Windows CMD

def main():
    bank = Bank()
    # bank.load_data()
    menu = Menu(bank)
    menu.run()

if __name__ == "__main__":
    main()