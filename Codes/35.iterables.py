#iterables = an object/collection that can return its elements one at a time
#            allowing it to iterated over in a loop

number = {1,2,3,4,5}

for item in number:
    print(item, end = " - ")

print()
#tuples() and lists[]  are iterable and set{} is not iterable

fruits = {"apple","banana","Guava","Pineapple"}
for fruit in fruits:
    print(fruit,end=" ")

print() 

dictionary = {"A": 2 ,
            "B": 3 ,
            "C": 4 ,}
#iterating over dictionary
for key in dictionary.keys():
    print(key,end=" ")
print()
for value in dictionary.values():
    print(value,end=" ")
print()
for key,value in dictionary.items():
    print(f"{key}:{value}")