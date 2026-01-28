import time

#time.sleep(3)
#print("times up")
# this means to wait for 3 seconds then print 

mytime=int(input("Enter the time in seconds: "))

#for x in reversed(range(0, mytime)):
 #print(x)
 #time.sleep(1)

#print("times up")
# this means print x in range then wait for 1 sec then print and so on till the range gets completed
#we can write reversed(range(0, mytime))
#or we could use step method means range(mytime, 0,-1)
#now to create a digital clock

for x in reversed(range(0, mytime)):
 seconds=x%60
 minutes=int(x/60)%60
 hours=int(x/3600)%60
 print(f"{hours:02}:{minutes:02}:{seconds:02}")
 time.sleep(1)
 #this means modulus 60 here helps to not exceed from 60 and divided by 60 to find the integers divided by the total seconds
# yaha par hourse ke liye % use karne ka koi matlab nahi tha kyuki ham sirf hours tak jarahe hai na ki days tak so it is of no use 
print("times up")