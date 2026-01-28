#super()= a function used in a child class to call methods from a parent class (superclass), and allows you to extend the functionality of the inherited methods

# for eg

class Shape:
    def __init__(self,color, isfilled):
        self.color=color
        self.isfilled=isfilled
        #ab ye wale do attributes ko hum sab children ke constructor me nahi daalenge balki sab children me hum parent construnctor ko buladenge
    
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.isfilled else 'not filled'}")

class Circle(Shape):
    def __init__(self, color, isfilled, radius):
        super().__init__(color, isfilled)
        self.radius=radius
    def describe(self):
     print(f"It is a circle with an area of {3.14 * self.radius * self.radius}")
     super().describe()

        
class Square(Shape):
    def __init__(self, color, isfilled, width):
        super().__init__(color, isfilled)
        self.width=width
    def describe(self):
     print(f"It is a square with an area of {self.width * self.width}")
     super().describe()

class Triangle(Shape):
    def __init__(self, color, isfilled, width, height):
        super().__init__(color, isfilled)
        self.width=width
        self.height=height
    def describe(self):
     print(f"It is a triangle with an area of {0.5 * self.width * self.height}")
     super().describe()
circle=Circle(color="red", isfilled=True, radius=5)
print(circle.color)
print(circle.color)
print(circle.isfilled)
print(f"{circle.radius}cm")


#agar hume ek attribute jo common hai vo sabme use karna hai to usko baar baar likhne se accha ek parent class banake kardo jisse ki usko sab children cllasses me bula kar attributes share kardo
#super(). ki jagah Shape. bhi karsakte hai this means hum us class ko bula rahe hai jiska naam Shape hoga puri similar cheese hai par explanation diff hai thoda slightly

circle.describe()
#when both super class and child class have same function the code will by default take the child function
# and this is called method overwriting
#but to use both the describe in the child function we use again the super
