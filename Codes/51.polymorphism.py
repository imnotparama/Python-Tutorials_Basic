# polymorphism is a greek word that means "Having too many faces or forms"
#              polt = many
#              morph = form
# 
# Two ways to achieve polymorphism in python
# 1. Inheritance = An object could be trated of the same type as a parent class
# 2. Duck typing = Object must have necessary attributes/methods

class Shape :
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
        

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area (self):
        return 0.5 * self.base * self.height

class Pizza(Circle):
    def __init__(self, toppings, radius):
        super().__init__(radius)
        self.toppings = toppings
        


shapes = [Circle(5), Square(7), Triangle(5,8),Pizza("Cheese",5)]

for i in shapes:
    print(f" Area = {i.area()}cm^2")
