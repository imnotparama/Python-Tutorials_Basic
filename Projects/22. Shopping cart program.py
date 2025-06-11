# Shopping cart program
#from turtledemo.penrose import start

items = []
prices = []
total = 0

while True:
    item = input("Enter the item you have bought  (Q to quit) : ")
    if item.lower() == "q":
        break
    else :
        price = float(input(f"Enter the price of the {item} in Rupees : Rs "))
        items.append(item)
        prices.append(price)
print("----- YOUR CART -----")
for item in items :
    print(item, end = " ")
print()
for price in prices:
    total  += price
print(f"Your total is {total} Rupees.")