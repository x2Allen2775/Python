#dates and time

import datetime
#isse the code will synced with the system time date

date= datetime.date(2025, 1, 2)

print(date)
#this give year-month-date

#for accessing todays date
today=datetime.date.today()
print(today)

#for time

time=datetime.time(12,30,0)
#this gives 12 hrs 30 mins and 0 sec
#for current time

now=datetime.datetime.now()
#this gives both date and time

#to format the result for this code

now =now.strftime("%H:%M:%S %d-%m-%Y")
#print(now)

#now lets take an example that to check that the target date is passsed by the current dat and time or not


targetdatetime=datetime.datetime(2030,1,2,12,30,1)
#year month day hr mins sec

currentdatetime=datetime.datetime.now()

if targetdatetime< currentdatetime:
    print("Target date has passed")
else:
    print("target date has not passed")
    