import data

def show_statement():
    if len(data.transactions) == 0:
        print("No transactions yet.")
    else:
        for t in data.transactions:
            print(t)