# for loops =execute a block of code afixed no of times
# you can iterate a range, string, sequence, etc

#for x in range(1, 11):
# for loop ke liye for likha the ek counter liya jo ki x hai let say in the range of 1 to 10 second no is exlusive hence 11
    #print(x)

    # this is basic syntax for for loop
#print("Happy New year!")

# now if we want to reverse the count down ve use reversed function
#for x in reversed(range(1, 11)):

   # print(x)

    
#print("Happy New year!")

#for x in range(1, 11, 2):

    #print(x)

    
#print("Happy New year!")
#this ,2 helps us to give only second position values starting from 1


#credit="1234-5678-9012-3456"
#for x in credit:
    #print(x)
    #means it can itrerate in any of the things like string or range or etc



# break and continue concept

for x in range(1, 21):
    if x==13:
        break
    else:
        print(x)


for x in range(1, 21):
    if x==13:
        continue
    else:
        print(x)