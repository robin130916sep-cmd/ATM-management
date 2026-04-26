from deposit import deposit_money
from display import display_balance
from withdraw import withdraw_money
from statement import statement_money

def atm():
    while True:
        print("\n===ATM SYSTEM===")
        print("\n1️⃣  Deposit Money")
        print("2️⃣  Display Money")
        print("3️⃣  Withdraw Money")
        print("4️⃣  Statement")
        print("5️⃣  Exit")

        choices = int(input("Enter Your Choices: "))

        if choices == 1: deposit_money()
        elif choices == 2: display_balance() 
        elif choices == 3: withdraw_money()
        elif choices == 4: statement_money()
        elif choices == 5:
            print("Thanks🙏")
            break
        else:
            print("Invalid Choices❌")

atm()