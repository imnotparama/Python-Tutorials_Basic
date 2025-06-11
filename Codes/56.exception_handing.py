# Exception = An event that interrupts the flow of a program
# (ZeroDivisionError,TypeError,ValueError)
#1.try 2.accept 3.finally

try:
    num = int(input("Enter a num :"))
    print(1/num)
except ZeroDivisionError:
    print("You cannot divide a number by Zero")

except TypeError:
    print("Only number can be Divided")

except ValueError:
    print("Only a number can be Divided")

finally:
    print("The code still runs even there is a error")