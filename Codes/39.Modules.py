#Modules = a file containing code you want to include in your program
#          use 'import' to include a module(Built in or your own )
#          useful to break up a large program reusable seperate files   
#print(help("modules"))
#import math as m
#from math import e # it is bit risky 
#print(e)
import example 

result = example.pi
result = example.square(3)
result = example.cube(3)
result = example.circumference(3)
result = example.area(3)
print(result)