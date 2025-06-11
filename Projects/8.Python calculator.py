# python calculator

operator = input("Enter a operator (+,-,*,/) : ")
num1 = float(input("Enter the 1st Number : "))
num2 = float(input("Enter the 2nd Number : "))

if operator == "+":
    result = num1 + num2
    print(round(result, 2))
elif operator == "-":
    result = num1 - num2
    print(round(result, 2))
elif operator == "*":
    result = num1 * num2
    print(round(result, 2))
elif operator == "/":
    result = num1 / num2
    print(round(result, 2))
else:
    print("Enter a valid operator !!")

