#class variables=shared among all instances of a class
#deined outside the constructor
#allow you to share data among all objects created from that class

# eg
class Student:
    #the following variable is the class variable
    #each object will share this variable
    classyear=2024
    numstudents=0
    def __init__(self, name, age):
        self.name=name
        self.age=age
        #this def is the constructor
        #and these self are instance variables
        #for modifying the class variable we will use class name not self
        Student.numstudents+=1


student1=Student("Spongebob", 30)
student2= Student("Patrick",35)

print(student1.name)
print(student1.age)

print(student1.classyear)
print(student2.classyear)
#both are same as they share hence we should use Student to make it look more clear to make more explicit to show that it is a class variable

print(Student.classyear)
print(Student.numstudents)
#this will give 2 as we have two objects yet student1 and 2
print(f"My graduating class of {Student.classyear} has {Student.numstudents} students")
print(student1.name)
print(student2.name)







