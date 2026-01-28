# Decorator = A function that extends the behavior of another function
#             w/o modifying the base function
#             Pass the base function as an argument to the decorator

#             @add_sprinkles
#             get_ice_cream("vanilla")    (here vanilla is the base function and add sprinkles is the decorator as shown and here its this anology because some people dont like sprinkles but vanilla is liked by all)

#for eg

def addsprinkles(func):
    def wrapper(*args, **kwargs):
        print("*You add sprinkles*")
        func(*args, **kwargs)
    return wrapper


def addfudge(func):
    def wrapper(*args, **kwargs):  #args and kwargs for accepting multiple attributes

        print("*You add fudge*")
        func(*args, **kwargs)
    return wrapper



@addsprinkles
@addfudge   #you can add multiple decorators to the base function

def geticecream(flavor):
    print(f"here is your {flavor} ice cream") #now if we just run the code with flavor addition it will give the error we will need to modify wrapper with *args and **kwargs


geticecream("vanilla")
#here we are not modifying the base function but extending it by adding sprinkles
#hamne wrapper function isliye kara hai kyuki hame ice cream ke sath sprinkles lagane hai na ki sirf sprinkles even then ice cream na aye


#now for eg add multiple decorators
#what if the base function is accepting attributes
