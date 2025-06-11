# Variables = A container for a value (String,integer,float,boolean)
# A Variable behaves as if it was the value it contains

#Strings
first_name = "Parama"
food = "pizza"
email = "hunterparama@gmail.com"
print(f"Hello {first_name}.")
print(f"You like {food}.")
print(f"your email is {email}.")

#Integers

age = 17
quantity = 3

print(f"Your are {age} years old.")
print(f"You are buying {quantity} items.")

#Float

price = 99.99
CGPA = 9.11
print(f"the price is {price} rupees. ")
print(f"Your CGPA is {CGPA}.")

# Boolean True or False

is_student = True
for_sale = False
print(f"Are you a student : {is_student}.")
if for_sale:
    print("That item was in sale.")
else:
    print("That item is not available")