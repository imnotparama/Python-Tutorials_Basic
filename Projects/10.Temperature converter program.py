# Temperature converter program

unit = input("Is this Temperature is in Celsius or Fahrenheit ? (°C/°F) : ")
temp = float(input("Enter the temperature : "))
unit = unit.capitalize()
if unit == "C":
    temp = round((temp * 9/5) + 32, 2)
    print(f"The Temperature is {temp} °F")
elif unit == "F":
    temp = round((temp - 32)* 5/9 , 2)
    print(f"The Temperature is {temp} °C")
else:
    print("Enter a valid unit C/F !!")

