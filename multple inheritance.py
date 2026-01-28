#multiple inheritence=inherit from more than one parent class c(a,b)
# multilevel inheritance =inherit from a parent which inherits from another parent
#c(b)<-b(a)<-a


#for eg
#class Prey:
   # def flee(self):
    #    print("this animal is fleeing.")


#class Predator:
#    def hunt(self):
#        print("This animal is hunting.")

#class Rabbit(Prey):
#    pass
#
#class Hawk(Predator):
#    pass

#class Fish(Prey, Predator):
#    pass

#rabbit= Rabbit()
#hawk=Hawk()
#fish=Fish()

#hawk.hunt()
#rabbit.flee()
# but not this
#rabbit.hunt()
#hawk.flee()
#fish.hunt()
#fish.flee()

#for eg of mult level....
class Animal:

    #now we will asign a constructor for giving names
    def __init__(self, name):
        self.name=name
    def eat(self):
        print(f"This {self.name} is eating.")


    def sleep(self):
        print(f"The {self.name} is sleeping.")

class Prey(Animal):
    def flee(self):
        print(f"this {self.name} is fleeing.")


class Predator(Animal):
    def hunt(self):
        print(f"This {self.name} is hunting.")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit= Rabbit("bugs")
hawk=Hawk("tony")
fish=Fish("nemo")

hawk.hunt()
rabbit.flee()

fish.hunt()
fish.flee()
#lets say here animal is grand parent and prey and predator are parents and the animals are children class
fish.sleep()