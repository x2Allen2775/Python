# validate user input excercise
#---user name is no more then 12 characters
#----username must not contain spaces 
#---- user name must not contain digits


name=input("Pls enter your username: ")
namecount=len(name)
namealp=name.isalpha()
namespace=name.count(" ")

if namecount<=12 and namealp and namespace == 0:
    print("You have entered a valid username.")

elif namecount>12 and namealp and namespace == 0:

 print("Username invalid pls enter a username less than 12 characters.")

elif namecount<=12 and not namealp and namespace == 0:
 print("Invalid username pls enter an username with using only alphabets")

if namecount<=12 and namealp and not namespace == 0:
 print("Invalid username pls enter an username without spaces")

