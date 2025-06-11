#inheritance = Allows a class to inherit and methods from another cladd 
#              Helps with code reusability and extensibility
#              Class Child(Parent)             
class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is asleep")

class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cat(Animal):
    def speak(self):
        print("MEOW!")

class Mouse(Animal):
    def speak(self):
        print("SQUEEK!")

dog = Dog("Rhony")
cat = Cat("Puskan")
mouse = Mouse("Mickey")

print(dog.name)
dog.eat()
cat.sleep()
cat.speak()