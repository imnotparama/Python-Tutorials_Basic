# args = allows us to explain multiple non key arguments = Arguments
# **kwargs = allows you to pass multiple keyword arguments = Keyword arguments
#            *unpacking operator
#            1. positional,2. DEFAULT,3.keyword,4.arbitary

def add(*args):
    total = 0
    for  i in args:
        total += i
    return total
print(add(1,2,3,4,5))  # positional arguments

print()

def username(*args):
    for arg in args:
        print(arg,end = " ")
    #Args is a tuple.

username("Mr","Spongebob","Squarepants","IV")

print()

def address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}",end=" ")
    #Kwargs is a dictionary.
address(house_no= "4",
        street="88th",
        city= "Chennai",
        state = "Tamilnadu",
        country = "India")
        
print()

def name(*args,**kwarg):
    for arg in args:
        print(arg,end = " ")
    print()
    for key,value in kwarg.items():
        print(f"{key} : {value}",end = " ")


name("Mr.","Spongebob","Squarepants","IV",
     House= "4",
     street= "88th",
     City= "Chennai",
     state = "Tamilnadu",
     country = "India")
