# super() = Functions used in a child class to call methods from a parent class (superclass).
#           Allows you to extend the funtionality of the inherited methods

class Shape :
    def __init__(self,color,is_filled):
        self.color = color
        self.is_filled = is_filled
    def describe(self):
        print(f"The color is {self.color} and {"filled" if self.is_filled else "not filled"}")


class Circle(Shape):
    def __init__(self,color, is_filled, radius):
        super().__init__(color,is_filled)
        self.radius = radius
    def describe(self):
        print(f"The area of the circle is {3.14 * self.radius *self.radius}cm^2.")
        super().describe()


class Square(Shape):
    def __init__(self,color, is_filled, length):
        super().__init__(color,is_filled)
        self.length = length
    def describe(self):
        print(f"The area of the sqaure is {self.length * self.length}cm^2.")
        super().describe()


class Triangle(Shape):
    def __init__(self,color, is_filled ,base, height):
        super().__init__(color,is_filled)
        self.base = base
        self.height = height
    def describe(self):
        print(f"The area of the triangle is {0.5 * self.base * self.height}")
        super().describe()


circle = Circle(color = "red",is_filled = True,radius = 5)
square = Square(color = "Blue",is_filled = False,length = 10)
triangle = Triangle(color = "Yellow",is_filled = True,base = 10,height = 5)

circle.describe()
square.describe()
triangle.describe()