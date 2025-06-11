#Duck typing = A another way of acheiving polymorphism besides inheritance
#              Object must  have the minimum necessary attributes or methods
#              if it looks  like a duck,and it quacks like a fuck then it must be a duck

class Animal:
    is_alive = True

class Dog (Animal):
    def speak(self):
        print("WOOF!!")

class Cat(Animal):
    def speak(self):
        print("Meow!!")

class Car:
    def speak(self):
        print("Vroom!!")
    is_alive = False


Animals = [Dog(),Cat(),Car()]

for Animal in Animals:
    Animal.speak()
    print(Animal.is_alive)