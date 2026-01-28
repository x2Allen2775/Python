#class methods= allow operations related to the class itself
#take(cls) as the first parameter, which represents the class itself. whil;e instance take self
# Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility functions that do not need access to class data
# Class methods = Best for class-level data or require access to the class itself

#for eg


class Student:

    count=0
    totalgpa=0
    def __init__(self,name, gpa):
        self.name=name
        self.gpa=gpa
        Student.count+=1
        Student.totalgpa+=gpa
    

    #instance method

    def getinfo(self):
        return f"{self.name} {self.gpa}"
    

    @classmethod
    def getcount(cls):
        return f"Total # of students: {cls.count}"
    @classmethod
    def getavggpa(cls):
        if cls.count==0:
            return 0
        else:
            return f"Avg. gpa is: {cls.totalgpa/cls.count:.2f}"

student1= Student("Spongebob", 3.2)
student2= Student("Spongebob1", 3.9)
student3= Student("Spongebob", 4)
print(Student.getcount())


print(Student.getavggpa())