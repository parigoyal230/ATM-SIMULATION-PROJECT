import data

def deposit():
    amt = int(input("Enter amount to deposit: "))
    data.balance += amt
    data.transactions.append(f"Deposited: {amt}")
    print("Amount deposited successfully!")