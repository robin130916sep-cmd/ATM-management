import data

def statement_money():
    print("\n===== ACCOUNT STATEMENT =====")
    
    if not data.transactions:
        print("No transactions yet.")
    else:
        for i, t in enumerate(data.transactions, start=1):
            print(f"{i}. {t}")
    
    print("-----------------------------")
    print(f"Available Balance: ₹{data.balance}")