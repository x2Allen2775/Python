#default arguments = a default value for certain parameters
#default is used when that argument is omitted
#make your function more flexible, reduces # of arguments
#1. positional, 2. default, 3.keyword, 4. arbitary

#def netprice(listprice, discount=0, tax=0.05):
    #return listprice(1- discount )*(1+tax)

#print(netprice(500, 0, 0.05))

#print(netprice(500))
#this means if we set a default value to the arguments then if we not give a data for certain variables it will take default and if we give a value intentionaly then it will automatically skip the default value


#exercise

import time
def count( end, start=0):
    for x in range(start, end+1):
        print(x)
        time.sleep(1)

    print("Done!")

count(10)
# we have written start after the end variable in the arguments because we should put the default arguments after the variables or arguments we put value on as vo fir sequencial nahi hoga
