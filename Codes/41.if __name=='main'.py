# if __name__ == __main__: (this script can be imported OR run standalone)
#                           Gunctions and classes in this module can be reused 
#                           Without the main block of code executing
#refer example

from exampleA import *
# import all functions and classes from example module

def fovourite_drink(drink):
    print(f"My favourite drink is {drink}")

def main():
    print('This is a example module')
    fovourite_drink('water')
    favourite_food("Tandoori")
main()    