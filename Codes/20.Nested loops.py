#nested loop = a loop within a another loop (outer, inner)
#                       outer loop :
#                               inner loop:

rows = int(input("Enter the number of rows : "))
column = int(input("Enter the number of columns :"))
symbol = input("Enter a symbol to be used : ")

for x in range(rows):
    for y in range(column):
        print(symbol, end = "") #  end used to specify what comes after each number
    print()# this print is on the outer loop helps to crate a rectangle