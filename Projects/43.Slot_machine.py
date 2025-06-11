#Slot machine program
import random 

def spin():
    symbols = ["💀", "🔔", "🍸", "🍒"]
    result = []
    for _ in range(3):
        result.append(random.choice(symbols))
    return result

def print_slot(row):
    print("****************\n")
    print(" | ".join(row))
    print("")
    print("****************\n")
def get_payout(row ,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "💀":
            return bet * 5
        elif row[0] == "🔔":
            return bet * 4
        elif row[0] == "🍸":
            return bet * 3
        elif row[0] == "🍒":
            return bet * 2
    return 0
def main():
    balance = 1000
    print("*************************")
    print("      Python Slots      ")
    print(" Symbols : 💀 🔔 🍸 🍒 ")
    print("*************************")
    while balance > 0:
        print(f"Your Balance = {balance}")
        bet = input("Enter your bet: ")
        if not bet.isdigit():
            print("Enter a Valid number !!")
            continue
        bet = int(bet)
        if bet > balance:
            print("Insufficient balance !!")
            continue
        if bet <= 0:
            print("Invalid bet !!")
            continue
        balance = balance - bet
        row = spin()
        print("Spinning.....")
        print_slot(row)
        payment = get_payout(row, bet)
        if payment > 0:
            print(f"You won {payment} !!")
            balance = balance + payment
        else:
            print(f"You lost {bet} !!")
        play_again = input("Do you want to Play Again (Y/N) : ")
        if play_again.lower() != "y":
            break




if __name__ == "__main__":
    main()