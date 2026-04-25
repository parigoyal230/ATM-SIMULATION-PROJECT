import data

def withdraw():
    amt = int(input("Enter amount to withdraw: "))
    
    if amt <= data.balance:
        data.balance -= amt
        data.transactions.append(f"Withdrawn: {amt}")
        print("Please collect your cash.")
    else:
        print("Insufficient balance!")