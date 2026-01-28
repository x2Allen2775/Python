#function= A block or reusable code
# place() after the fuction name to invoke  it
# now if have to write happy birthday song three time i dont need to write it three times i can define a fuction only once and use the function name other names
#def happybirthday():
    
    #print("Happy Birthday To You!")
    #print("You ra old!")
    #print("Happy Birthday To You!")
    #print()




#def happybirthday(name):
    
    #print(f"Happy Birthday To {name}!")
    #print("You ra old!")
    #print("Happy Birthday To You!")
    #print()

#happybirthday("Bro")
# when using the predefined function just like we did three times earlier there if we write anything it will send the data to the function and it is called a ARGUMENT
#this means we are sending data of bro text to the function where name is the temporary variable which accepts the data and chamges or use it as coded and hence we are using the variable in the code to be used differently as changed by the msg sended

# now if we need to add or send multiple data then we will use commas

#def happybirthday(name, age):
    
    #print(f"Happy Birthday To {name}!")
    #print(f"You are {age} years old!")
    #print("Happy Birthday To You!")
    #print()

#happybirthday("Bro", 40)

#here oder of deifining the temporary variable and the data sent should be in specific order other wise the for eg here bro will be in age variable and vice versa
#another example ahead=====>


#def display(username, amount, duedate):
    #print(f"Hello {username}")
    #print(f"your bill of ${amount: .2f} is due: {duedate}")

#display("Bro", 34.45, "01.01.25")

# return= statement used to end a function and send a result back to the caller

#def add(x, y):
    #z=x+y
    #return z
#print(add(1, 2))
#this means return helps us to use the function and return the specific value back to the fuction to use as coded
#another example ahead
def createname(first, last):
    first=first.capitalize()
    last=last.capitalize()
    return first+ " "+last

fullname= createname("spongebob", "squarepants")
print(fullname)