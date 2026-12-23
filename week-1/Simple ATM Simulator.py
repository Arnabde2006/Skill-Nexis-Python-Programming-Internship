# Simple ATM Simulator

balance = 1000
correct_pin = "1234"

# Functions
def check_balance():
    print("Current Balance: ₹", balance)

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: ₹"))
    balance += amount
    print("Deposit successful.")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: ₹"))
    if amount <= balance:
        balance -= amount
        print("Withdrawal successful.")
    else:
        print("Insufficient balance.")

# Login
pin = input("Enter ATM PIN: ")

if pin == correct_pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using the ATM!")
            break
        else:
            print("Invalid choice. Try again.")
else:
    print("Incorrect PIN. Access Denied.")