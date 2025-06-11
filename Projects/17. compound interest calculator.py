# python compound interest calculator

while True:
    principle = float(input("Enter the Principle amount : "))
    if principle < 0:
        print("Principle cannot be less than zero.")
    else :
        break

while True:
    rate = float(input("Enter the rate of interest in percentage  : "))
    if rate < 0 :
        print("Rate cannot be less than zero.")
    else :
        break
while True:
    time = int(input("Enter period of time in years : "))
    if time < 0:
        print("Time cannot be less than and equal to zero .")
    else :
        break

total = principle * pow((1+ rate/100) , time)

print(f"You have to pay {total:.2f} Rupees in {time} years.")
