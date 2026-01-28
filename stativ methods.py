# Static methods = A method that belong to a class rather than any object from that class (instance)
#                 Usually used for general utility functions

#Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility functions that do not need access to class data


class Employee:
    def __init__(self, name, position):
        self.name=name
        self.position=position

    def getinfo(self):
        return f"{self.name}={self.position}"
    
    #now will create a stattic method
    @staticmethod
    def isvalidposition(position):
        validpsoitions=["Manager","Cashier","Cook","Janitor"]
        return position in validpsoitions
    #it helps to ensure that we dont rely on any objects to run this method


#rather that making separate obejcts like employee1=..... we can use the static method

print(Employee.isvalidposition("Cook"))

#now lets make some employee object
employee1 = Employee("Eugene", "Manager")
employee2 = Employee("Squidward", "Cashier")
employee3 = Employee("Spongebob", "Cook")

print(employee1.getinfo())