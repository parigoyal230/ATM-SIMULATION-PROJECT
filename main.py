from deposit import deposit
from withdraw import withdraw
from balance import show_balance
from statement import show_statement

while True:
    print("\n--- ATM MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Balance")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        deposit()
    elif choice == '2':
        withdraw()
    elif choice == '3':
        show_balance()
    elif choice == '4':
        show_statement()
    elif choice == '5':
        break
    else:
        print("Invalid choice!")

deposit()