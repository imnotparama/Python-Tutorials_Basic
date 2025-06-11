# Decorator = A function that extends the behaviour of another function
#             w/o modifying the base function
#             Pass the function as an argument to the detector
# 
# @add.sprinkles
# get_ice_cream("Vannila")

def add_toppings(func):
    def wrapper(*args,**kwargs):
        print("*You added Sprinkles ✨*")
        func(*args,**kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args,**kwargs):
        print("*You added Fudge 🍫*")
        func(*args,**kwargs)
    return wrapper

@add_fudge
@add_toppings
def ice_cream(flavour):
    print(f"Here is {flavour} Ice cream !")

ice_cream("Vannila")