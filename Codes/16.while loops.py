# While loop = execute some code WHILE some conditions remain true
name = input("Enter your name : ")

while name == "":
    print("You did not enter your name.")
    name = input("Enter your name : ")

print(f"Hello {name} !!")

#exercise 2

num = int(input("Enter a number between 1 - 10 : "))

while num<1 or num>10 :
    print("Invalid !")
    num = int(input("Enter a number between 1 - 10 : "))

print(f"The selected number is {num}")
