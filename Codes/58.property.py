#property = A decorator used to define a mrthod as a property (it can be accessed like an attribute)
#           Benifit: Add additional logic when read,write, or delete attributes
#           gives you getter, setter and deleter methods

class Rectangle():
    def __init__(self, width,height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return f"{self._width} cm"
    @property
    def height(self):
        return f"{self._height} cm"
    
    @width.setter
    def width(self, value):
        if value > 0:
            self._width = value
        else:
            return 0
    @width.setter
    def height(self, value):
        if value > 0:
            self._height = value
        else:
            print("The value must be greater than 0")
    @width.deleter
    def width(self):
        del self._width
        print("The width has been deleted.")
    @height.deleter
    def height(self):
        del self._height
        print("The height has been deleted.")
    
rectangle = Rectangle(5,10)

rectangle.width = 6
rectangle.height = 7


del rectangle.width
del rectangle.height

    