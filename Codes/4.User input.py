# input() = A function that prompts the user to enter data
#returns the entered data as a string

name = input("What is your name ? ")
age = int(input("How old are you ? "))
age  += 1
print(f"Hello {name}!.")
print(f"You are {age} years old.")

#Area of a rectangle

length = float(input("Enter the length of the rectangle : "))
width = float(input("Enter the width of the rectangle :"))
area = length * width
print(f"The area of the rectangle is {area} square units.")

# Shopping cart program

item = input("What item would you like to buy? : ")
price = float(input("What is the price? :"))
quantity = int(input("How many would you like to buy? :"))
total = price * quantity

print(f"you have bought {quantity} x {item}/s.")
print(f"Your total is {total}. ")
