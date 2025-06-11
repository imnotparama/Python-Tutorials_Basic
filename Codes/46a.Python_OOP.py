#object = "A Bundle of related attributes (variable) and methods (Functions)"
#          Ex.Phone,cup,book
#          You need a "Class" to create many objects

#class = (Blueprint )ised to design the structure and layout of an object

from car import Car 

car1 = Car("Mustang",2023,"Black",False)
car2 = Car("Lambo",2025,"orange",True)
car3 = Car("Tesla",2024,"silver",True)

print(car1.model)# where the the "." is refer as the attribute access operator
print(car2.year)
print(car2.color)
print(car3.for_sale)
car3.stop()
car2.drive()
car1.describe()