# Static methods are belong to a class rather than any object from that class (instance )
# Usually used for general utility functions

# Instance methods = best for operations on instances of the class (Objects)
# Static methods = Best for the utility function that do not need access to class data


class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role
    def get_info(self):
        return f"{self.name} is a {self.role}"

    #static method
    @staticmethod
    def is_valid(role):
        valid_roles = ['Manager', 'Developer', 'Designer']
        return role in valid_roles

employee1 = Employee('John', 'Manager')
employee2 = Employee('Jane', 'Designer')
employee3 = Employee('Bob', 'Engineer')



print(Employee.is_valid("Sceintist"))
print(employee1.get_info())
print(employee2.get_info()) 
print(employee3.get_info())     
