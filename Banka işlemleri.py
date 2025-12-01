
accounts = {}

def create_account(name, bank, balance=0):
    if name in accounts:
        print(f"Account already exists for {name}.")
    if name not in accounts:
        accounts[name] = {"bank": bank, "balance": balance}
        print(f"Account created for {name} at {bank} bank. Your balance: {accounts[name]['balance']}")

def check_balance(name):
    if name not in accounts:
        print(f"No account found for {name}.")
        return
    # Not: Orijinal kodda banka adı sabit yazıyordu, burada veriden çekiyoruz.
    print(f"{name}'s balance at {accounts[name]['bank']} bank is {accounts[name]['balance']}. ")

def deposit(name, amount):
    if name not in accounts:
        print(f"No account found for {name}.")
        return
    if amount <= 0:
        print("Please enter a valid amount.")
        return
    accounts[name]["balance"] += amount
    print(f"{amount} deposited to {name}'s account. Current balance: {accounts[name]['balance']}")

def withdraw(name, amount):
    if name not in accounts:
        print(f"No account found for {name}!")
        return
    if amount <= 0:
        print("Please enter a valid amount.")
        return
    if amount > accounts[name]["balance"]:
        print(f"Insufficient funds. {name}'s current balance: {accounts[name]['balance']}")
        return
    accounts[name]["balance"] -= amount
    print(f"{amount} withdrawn from {name}'s account. New balance: {accounts[name]['balance']}")

def say_hello():
    print("Hello, welcome to the online banking system.")

say_hello()

def main_menu():
    while True:
        print(" 1. Create Account")
        print(" 2. Check Balance")
        print(" 3. Deposit Money")
        print(" 4. Withdraw Money")
        print(" 5. Exit")
        
        choice = input(" Select the operation you want to perform (1-5): ")

        if choice == "1":
            name = input("Customer Name: ")
            bank = input("Bank Name: ")
            # Kullanıcıdan sayı girişi alırken hata olmaması için try-except kullanılabilir ama
            # orijinal yapıya sadık kalarak float dönüşümü yapıyoruz.
            balance = float(input("Starting balance (Default 0): ")) 
            create_account(name, bank, balance) 
        elif choice == "2":
            name = input("Customer Name: ")
            check_balance(name)
        elif choice == "3":
            name = input("Customer Name: ")
            amount = float(input("Enter amount to deposit: "))
            deposit(name, amount)
        elif choice == "4":
            name = input("Customer Name: ")
            amount = float(input("Enter amount to withdraw: "))
            withdraw(name, amount) 
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid selection. Please choose between 1-5.")

main_menu()

