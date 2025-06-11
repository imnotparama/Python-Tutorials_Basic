import math

x = 8.4

print(math.pi)
print(math.e)
square_root = math.sqrt(x)
print(square_root)
print(math.ceil(x)) #rounding of to nearby highest value in a decimal number
print(math.floor(x))# rounding of to nearby lowest value in a decimal number


# circumference of the circle

radius_1 = float(input("Enter the radius of the circle : "))
circumference = 2 * math.pi * radius_1
circumference = round(circumference, 2)

print(f"The circumference of the circle is : {circumference} units.")

# area of the circle

radius_2 = float(input("Enter the Radius of the Circle : "))
area = math.pi * pow(radius_2,2)
area = round(area, 2)

print(f"The area of the circle is {area} sq units.")

#pythagorous theorem

a = float(input("Enter Side A : "))
b = float(input("Enter Side B : "))

c = round(math.sqrt(pow(a,2) + pow(b,2)),2)

print(f"The Value of side C = {c}")