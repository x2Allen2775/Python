#while loop= execute some code while some condition remains true

#for eg
#name =input("Enter your name: ")
#while name=="": #while name wali condition puri hai tab tak warna exit hona hai
    #print("You did not enter your name")
    #name =input("Enter your name: ")
#print(f"your name is {name}")
#this statement is required as it exits the loop when the condition becomes untrue otherwise it will become something called infinite loop


#age=int(input("Enter your age"))

#while age <0 or age==0:
 #print("This age cant be possible")
 #age=int(input("Enter your age"))
#print(f"Your age is {age}")



#food=input("Pls enter a food you like( press q to quit)")

#while not food=="q":
    #print(f"You like {food}")
    #food=input("Pls enter another food you like( press q to quit)")
#print("bye")


num=int(input("Choose and press a no between 1 to 10"))

while num >10 or num <1:
    print("You have entered a no out of our range.")
    num=int(input("Choose again and press a no between 1 to 10"))

print(f"You have chose no {num}")
