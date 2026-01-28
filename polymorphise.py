# polymorphism= greek word that means to "have many forms or faces"
# poly= many
#morphe= form
# two ways to achieve polymorphism
#1. inheritance = an object could be treated of the same type as a parent class
# 2. "Duck typing"= object must have necessary attributes/ methods

# for eg for the first type

from abc import ABC, abstractmethod
class Shape:
   @abstractmethod
   def area(self):
       pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius=radius
    def area(self):
       return 3.14*self.radius**2

class Square(Shape):
    def __init__(self, side):
        self.side=side 
    def area(self):
       return self.side**2   
class Triangle(Shape):
    def __init__(self, base, height):
        self.base=base 
        self.height=height 
    def area(self):
        return self.base * self.height * 0.5
    

#lets create a class of outof the box topic
class Pizza(Circle):
    def __init__(self, topping, radius):
        super().__init__(radius)
        self.topping = topping
        self.radius = radius





shapes= [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]

# each of the shapes have two forms meaning the type of the polygon and it is also a shape



for shape in shapes:
    print(shape.area())

    #since pizza is not inheriting shapes hence if we just write without inheriting then hence it will show an error that it is not a attribute or smthing like that while if we conswide that it is  a circle we can do that ki circle se inherit karwade