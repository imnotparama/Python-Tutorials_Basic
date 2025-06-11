# Python Banking program

def show_balance(balance):
    print("Your banlance is: ", balance)
    
def deposit():
    amount = float(input("Enter the amount to deposit: "))
    if amount < 0:
        print("Invalid amount. Please enter a positive number.")
        return 0
    else:
        return amount
    
def withdraw(balance):
    amount = float(input("Enter the amount to withdraw: "))
    if amount > balance:
        print("Insufficient funds. Please enter a smaller amount.")
        return 0
    elif amount < 0:
        print("Invalid amount. Please enter a positive number.")
        return 0
    else:
        return amount

def main():
    balance = 0
    is_running = True
    while is_running:
        print("     Banking Program    ")
        print("1.Check Balance.")
        print("2.Deposit amount.")
        print("3.Withdraw amount.")
        print("4.Exit.")
        choice = input("Enter your choice(1-4): ")
        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            amount = deposit()
            balance += amount
        elif choice == "3":
            amount = withdraw(balance)
            balance -= amount
        elif choice == "4":
        
            print("Thank You for Banking with us!!")
            is_running = False
        else:
            print("Invalid choice. Please choose a valid option.")
main()