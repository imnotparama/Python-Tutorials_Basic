#python calculator


weight = float(input("Enter your weight : "))
unit = input("Kilograms or Pounds K/L : ")
unit = (unit.capitalize())
if unit == "K" :
    result =  weight * 2.205
    print(f"Your weight is {round(result, 1)} Lbs.")
elif unit == "L":
    result = weight / 2.205
    print(f"Your weight is {round(result, 1)} Kgs.")
else:
    print("Error !! Enter a valid unit")