#*args= allows you to pass multiple non key arguments
#**kwargs=allows you to pass multiple keyword arguments
#* unpacking operator


  #*args makes a tuple of the sent data means it will form a tuple of 123 here


#def displayname(*args):
   # for arg in args:
        #print(arg, end=" ")

#displayname("Bitchless", "Nigga", "ohh")
#due to this *args here  these different names are collectively making a tuple on which the functions loop is iterating


#**kwargs---------

#def printadd(**kwargs):
    #for value, key in kwargs.items():
        #print(f"{key}: {value}")

#printadd(street="asdasd",city="adsada",state="dscsad",zip="201018")

#here by usings **kwargs the print add arguments are being collected as a dictionary and then we can use the dictionary as it is



# new ex

def shippinglabel(*args, **kwargs):
    #pehle args ana chahiye not otherway around
    for arg in args:
        print(arg,end=" ")
    print()
    for value in kwargs.values():
        print(value, end=" ")   
    

shippinglabel("jhbsfd", "adaudha", "asdajhd","ashdb",street="hbzcd", apt="hvds")



#now i want street in one line and apt on second
def shippinglabel(*args, **kwargs):
    #pehle args ana chahiye not otherway around
    for arg in args:
        print(arg,end=" ")
    print()
    print(f"{kwargs.get('street')}")
    #'' single isliye kyuki fir python will get confused
    print(f"{kwargs.get('apt')}")
    

shippinglabel("jhbsfd", "adaudha", "asdajhd","ashdb",street="hbzcd", apt="hvds")





#now i want street in one line and apt on second
def shippinglabel(*args, **kwargs):
    #pehle args ana chahiye not otherway around
    for arg in args:
        print(arg,end=" ")
    print()
    if "apt" in kwargs:
     print(f"{kwargs.get('street')}")
    #'' single isliye kyuki fir python will get confused
     print(f"{kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")
    #'' single isliye kyuki fir python will get confused
     
    

shippinglabel("jhbsfd", "adaudha", "asdajhd","ashdb",street="hbzcd",)
#now if apt is not there
