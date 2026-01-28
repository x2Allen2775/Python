# Magic methods = Dunder methods (double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of Python’s built-in operations.
#                 They allow developers to define or customize the behavior of objects
# for eg

class Book:

    def __init__(self, title, author,numpages):
        self.title=title
        self.author=author
        self.numpages=numpages

    def __str__(self):
        return f"'{self.title}' by {self.author}"
    

    def __eq__(self, other):
        return self.title==other.title and self.author==other.author
    #after this it will be true if they have same data stored in book 1 and book 2

    def __lt__(self,other):
        return self.numpages<other.numpages
    
    def __gt__(self,other):
        return self.numpages>other.numpages
    
    def __add__(self,other):
        return self.numpages +other.numpages

    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    def __getitem__(self, key):
     if key =="title":
        return self.title
     #if the value we give is key than it will return the title




book1=Book("The hobbit","JRR tolkeien", 310)
book2=Book("The ho47bit","JRRsfddfdsfdsrkeien", 234)
book3=Book("The hodsjcsbkit","JRdsfddesfn", 3430)
print(book1)
#this fives memory location not the data stores
#hence we used __str__


#now 
print(book1==book2)
#this will still give false hence to resolve we will use __eq__

#similarly for > or <
print(book2<book3)
print(book2>book3)
print(book2+book3)
print("Hobbit" in book1)

#to get the value of any attribute from the class
print(book1['title'])
