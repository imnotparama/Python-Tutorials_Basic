#variable scope = where a variable is visble and accessible 
# scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in

def func1():
    print(x)
def func2():
    print(x)

x = 3

func1()
func2()

from math import e
def func3():
    print(e) # built-in variable


func3()  # Output: 2.718281828459045