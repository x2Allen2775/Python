# @property= decorator used to define a method as aa property(it can be accessed like an attribute)
# benefits:Add additional logic when read, write, or delete attributes
#gives you getter, setter, and deleter method

#for eg

class Rectangle:
    def __init__(self, width, height):
        self._width=width
        self._height=height
        #now this is some extra info that if ww prefic the attributes with _ then they will become private and when calling by printing we also use _ to call for a private attribute
#now if we need the height and width we will not get from this but from property because they are private now and we will call also from out side
    
    @property
    def width(self):
        return f"{self._width:.1f}cm"

    @property
    def height(self):
        return f"{self._height:.1f}cm"

# now for the setter getter was above we will now create again a method like follows

    @width.setter
    def width(self, newwidth):#we dont need the same name hence wemaking a new name
        if newwidth>0:
            self._width=newwidth
        else:
            print("Width must be greater than zero")
   
    @height.setter
    
    def height(self, newheight):#we dont need the same name hence wemaking a new name
        if newheight>0:
            self._height=newheight
        else:
            print("Height must be greater than zero")

    #now lets use del method to delete 
    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("height has been deleted")
rectangle= Rectangle(3,4)

#lets make width 0 to check our msg
rectangle.width=0

print(rectangle.width)
print(rectangle.height)

#lets say i want to now add attributes giving instructions that i need one decimal place and then a cms after it for this i will create a method


del rectangle.width
del  rectangle.height