#duck typing = another way to achieve polymorphism beside inheritance
#objects must have the minimum necessary attributes/ methods
# "If it looks like a duck and quacks like a duck, it must be a duck."

#as long as an attribute or method resembles another it can be considered to be like that.
# for eg

class Animal:
    alive=True

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

#they have one commonaloity that they both are animal
#now lets make a class which is not have commonaity
class Car:

    alive =True
    def horn(self):
        print("Honk!")
#now it will give error because car doew not have minimum attributes or methods to come under animal list
#but if we change the orn to speak it will then work bcoz then it is sharing an attribute

animals=[Dog(),  Cat(), Car()]

for animal in animals:
    animal.speak()
    print(animal.alive) #but now it will give error as it is not sharing the alive attribute in car
    #but if we add alive in car it will not give the error
