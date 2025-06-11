# class variables = shared among all instances of a class
#                   Defined outsude the constructor
#                   Allow you to share the data among all objects created from that class

class Student:
    no_of_student = 0
    graduating_year = 2028

    def __init__(self,name,age):
        self.name = name
        self.age = age
        Student.no_of_student += 1
student1 = Student("Pandi",17)
student2 = Student("Gopal",18)
student3 = Student("Gopi","21")
student4 = Student("Monish",19)

print(f"{student1.name}'s graduating year is {Student.graduating_year}")

print(student1.name)
print(student2.age)
print(Student.no_of_student)

        