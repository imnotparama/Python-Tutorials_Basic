#Class Methods = Allow operations realted tto the class itself
#                Take (cls) the first parameter, which represents the class itself.

# best for class level data or require access to the class itself

class Students:
    count = 0
    avg_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Students.count += 1
        Students.avg_gpa += gpa

    @classmethod
    def get_count(cls):
        return cls.count
    @classmethod
    def get_avg(cls):
        return cls.avg_gpa / cls.count
    
student1 = Students('John', 3.5)
student2 = Students('Jane', 3.8)
student3 = Students('Bob', 3.2)


print(Students.get_count())  
print(Students.get_avg())  