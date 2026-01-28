#multithreading= used to perform multiple tasks concurrently (multitasking)
#good for I/O bound tasks like reading or fetching data from apis
#threading.Thread(target=myfunction)


import threading
import time


def walkdog(first):
    time.sleep(8)
    print(f"You finished walking {first}")

def takeouttrash():
     time.sleep(2)
     print("You take out the trash")


def getmail():
     time.sleep(4)
     print("You get the mail.")

#lets say these chores take time to help our understanding so we will use sleep method for our understanding


walkdog()
takeouttrash()
getmail()
#these are running on the same thread which is main meaning order is important, but we can also accomplish these tasks simultaneously


#for eg

chore1= threading.Thread(target=walkdog, args=("Scooby",))  #calling the constructor
chore1.start()  #starting the process

#lets say the walking the dog task accept some attributes for this we will write args= after the target and if only 1 attribute is there then we will use a comma after it to tell python it is a tuple not a string




chore2= threading.Thread(target=takeouttrash)
chore2.start()

chore3= threading.Thread(target=getmail)
chore3.start()


#meaning now all the taks are happeing at the same time 

#now if i want to print that all chores ar ecompleted after all the tasks we will use join method if will wait for these tasks to complete and then only proceed to execute all the remaing code

chore1.join()
chore2.join()
chore3.join()

print("All chores are complete")