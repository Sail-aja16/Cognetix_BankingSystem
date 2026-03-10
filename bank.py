import os

FILE_NAME = "account.txt"

def read_balance():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            f.write("0")
        return 0
    with open(FILE_NAME, "r") as f:
        return float(f.read())

def write_balance(balance):
    with open(FILE_NAME, "w") as f:
        f.write(str(balance))

def deposit():
    balance = read_balance()
    amount = float(input("Enter amount to deposit: "))
    
    if amount <= 0:
        print("Invalid amount")
        return

    balance += amount
    write_balance(balance)
    print("Deposit successful")

def withdraw():
    balance = read_balance()
    amount = float(input("Enter amount to withdraw: "))
    
    if amount > balance:
        print("Insufficient balance")
        return

    balance -= amount
    write_balance(balance)
    print("Withdrawal successful")

def check_balance():
    balance = read_balance()
    print("Current Balance:", balance)

while True:
    print("\n--- Banking System ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        deposit()
    elif choice == "2":
        withdraw()
    elif choice == "3":
        check_balance()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice")
