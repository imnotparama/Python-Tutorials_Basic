# conditional clause = a one line shortcut for the if-else statements (ternary operator)
#                      Print or assign one of the two values based on a condition
#                      X if condition else Y

num = 75
a = 18
b = 7
age = 18


#result = "EVEN " if num%2 == 0 else "ODD"
#result = "Major" if age >= 18 else "Minor"
#result = "POSITIVE" if num > 0 else "Negative"
#result = "Virat is the Goat" if a>b else "Mahi is the Goat"
min_num = "a is smaller than b" if a<b else "b is smaller than a"
max_num = "a is bigger than b" if a>b else "b is bigger than a"

print(max_num)