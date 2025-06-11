# MEmbership operators = used to test whether a value or variable is found in a sequence
#                        (String,List,Tuple,set,Dictionary)
#                         1.in
#                         2.not in


# String 
#word = "APLLE"

#input= input('Enter a word that need to be checked in the  original word :  ')
#if input in word:
#    print(f'{input} is found in the word')
#else:
#    print(f'{input} is not found in the word.')


# List,Sets,Tuple

#students = {"Spongebob","Pandi","Suresh","Parama"}
#student = input("Enter a student name that need to be checked in the  original list :")
#if student in students:
#    print(f'{student} is found in the list')
#else:
#    print(f'{student} is not found in the list.')


# Dictionaries

#grades = {"Pandi":"C",
#          "Harry":"A",
#          "Parama":"A+",
#          "Sarguru":"D",
#          "Suresh":"F"}
#grade = input("Enter the name of the student you want to check the grade : ").capitalize()
#
#if grade in grades:
#    print(f"{grade}'s grade is {grades[grade]}.")
#else:
#   print(f"{grade} was not found.")


email = "hunterparama@gmail.com"

if "@" and  "." in email:
    print("Email is valid")
else:
    print("Email is not valid")
