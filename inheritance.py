#inheritance = allows a class to inherit attributes and methods from another class
#helps with code reusability and extensibilty
#class child(parent)  also know as Sub(Super)
#for eg
class Animal:
    def __init__(self, name):
        self.name=name
        self.isalive=True
    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Dog(Animal): #dog is inheriting all the attributes from animal class
 def speak(self):
     print("WOOF!")

class Cat(Animal):
    def speak(self):
     print("MEOW!")
class Mouse(Animal):
    def speak(self):
     print("SQUEEK!")

dog=Dog("Scooby")
cat=Cat("garfield")
mouse=Mouse("mickey")

print(dog.name)
print(dog.isalive)
dog.eat()
cat.sleep()

#this is convinient as we not need to copy the method in every class even with pass we can inherit from that one class
#the children class can have there own attributes also which are different from each other
mouse.speak()