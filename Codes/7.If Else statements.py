#If = Do some code only some condition is true
# Else do something else

age = int (input("Enter your age : "))

if age >= 18:
    print("You are now signed up.")
elif age < 0:
    print("You need to born to sign in.")
elif age > 80 :
    print("You are too old to sign up.")
else:
    print("You must be 18+ to signed")

#Project 2

response =input("Would you like to have some food Yes/No : ").capitalize()

if response == "Yes" :
    print("Your food is on the way!!")
else:
    print("Ok Give a call when you need food !")

#Project 3

name = input("Enter you Name : ")
if name == "":
    print("You are not entered your name.")
else:
    print(f"Hello {name}")

#project 4

for_sale = True

if for_sale:
    print("The product is on sale.")
else:
    print("This product is not on sale.")