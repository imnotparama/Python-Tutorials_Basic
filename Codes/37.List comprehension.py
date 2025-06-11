# list comprehension = a concise way to create lists in python 
#                      compact and easier to read the traditional loops
#                      [expression for value in iterable if condition]
#doubles = [num *2  for num in range(1,11)]
#triples = [x * 3 for x in range(1,11)]
#half = [y/2 for  y in range(1,11)]
#print(half)
#print(doubles)
#print(triples) 

#fruits = ["apple","orange","strawberry","banana"]
##fruits = [fruit.upper() for fruit  in fruits]
#letters = [letter[0] for letter  in fruits]
#print(fruits)
#print(letters)

#nums = [1,2,-3,-4,5,6,-7,-8]

#even_num = [num for num in nums if num % 2 == 0]# % is a remainder
#odd_num = [num for num in nums if num % 2 == 1]
#pos_num = [num for num in nums if num >= 0]
#neg_num = [num for num in nums if num < 0]
#print(even_num)
#print(odd_num)
#print(pos_num)
#print(neg_num)  

grades = [85,75,26,99,54,65,72,32,69,45,14,40,39,56,42,37]

pass_mark = [grade for grade in  grades if grade >= 40]

print(pass_mark)