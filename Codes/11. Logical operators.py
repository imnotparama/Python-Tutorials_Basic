# logical operators = evaluate multiple condition(or, and , not )
#                     or = at least one condition must be true
#                     and = both conditions must be true
#                      not = inverts the conditions (not False, not True)

# OR

temp = float(input("Enter the temperature outside in celsius : "))

if temp >= 40 or temp<= 0:
     print("The trip has been cancelled !!")
else:
    print("We are still going for the trip.")

# and and not

temp_1 = float(input("Enter the temperature outside in celsius : "))
is_sunny = True
if temp_1 <= 0 and is_sunny:
    print("It is COLD outside.")
    print("It is SUNNY.")
elif 25 >= temp_1 >= 15 and is_sunny:
    print("It is WARM outside.")
    print("It is SUNNY.")
elif temp_1 >= 35 and is_sunny:
    print("It is HOT outside.")
    print("It is SUNNY.")
elif temp_1 <= 0 and not is_sunny:
    print("It is COLD outside.")
    print("It is CLOUDY.")
elif 25>= temp_1 >= 35 and not is_sunny:
    print("It is WARM outside.")
    print("It is CLOUDY.")
elif temp >= 35 and not is_sunny:
    print("It is HOT outside.")
    print("It is CLOUDY.")
else :
    print("INVALID !!")
