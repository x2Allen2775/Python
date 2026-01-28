#module= a file  containing code you want to include in your program
#use 'import' to include a module (built in or your own)
#useful to break up a large program reusable separate files

#we will use import to import the modules and we can rename as well (type of a nick name)
#import math
#import math as m
#or use  the following
#from math import pi
#print(pi)
# this helps us to directly use the functions included in the modulus or only import a specific function

import exampleformodule 
result=exampleformodule.pi
result=exampleformodule.square(3)
result=exampleformodule.cube(3)
result=exampleformodule.circum(3)
result=exampleformodule.area(3)


print(result)

