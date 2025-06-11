# Concession stand program
# Dictionaries {key : value}

menu = {"Pizza":300,
        "Popcorn":300,
        "Coke": 200,
        "Nachos" : 200,
        "Sandwich": 100,
        "Burger": 120,
        "Frenchfries": 70}

cart = []
total = 0

print("-_-_-_-_-_-_-MENU-_-_-_-_-_-_-")
for keys,values in menu.items():
    print(f"{keys:30}:{values}")
print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-")

while True :
    food = input("Select an item from the menu (Q to quit) : ").capitalize()
    if food == "Q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

print("-_-_-_-_-_-_-_-YOUR ORDER_-_-_-_-_-_-_-_-")

for food in cart:
    total += menu.get(food)
    print(food)
print()
print(f"Your total is {total} Rupees.")

