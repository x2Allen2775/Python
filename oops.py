#object= a "bundle" of related attributes (variables) and methods (functions)
# ex. phone, cup, book
#you need a "class" to create many objects

#class= (blueprint) used to design the structure and layout of an object

# attributes are all the variables of something like stated ex above for eg of phone it will have like variable of status of running variable of number etc
# methods are all the functions of the stated thing like for eg phone 

#for eg lets make a class of car

class Car:
    def __init__(self, model, year, color, forsale):
        #this is a future topic why init syntax is being used so lets just say for now the this has to be learnt and self is the car or in general sense of which the class is being made other are other variables and this works as a function
       self.model=model
       self.year=year
       self.color=color 
       self.forsale=forsale
       #here we are using self.variable name to specify that these are variables of this class
       #agar pehli baar padhrahe to skip this then proceed and then again come back to read as this is now going to be methods the following
       #methods are the actions the objects can perform
    def drive(self):
           print("You can drive the car.")
           print(f"You drive the {self.model}.")
    def stop(self):
           print("you can stop the car.")
    def describe(self):
         print(f"{self.year} {self.color} {self.model}")

#now to construct a car object we need to name a unique name to the car
car1=Car("BMW",2025,"Green",False)
car2=Car("Van",2024, "blue", True)



print(car1)
#we dont send back the data for self but for all other variables
#only writing car1 in print will give the memory access code and to get a variiable printted write car1.model or etc
print(car1.model)
print(car2.model)

#or to organzine better just write the class in another python file and write in this filwe import Car from car


#methods contd

car1.drive()
car1.stop()
car1.describe()