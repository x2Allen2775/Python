#python writing files(.txt, .json, .csv)

#first .txt

#employees=["Eungene","Squidward", "Spongebob","Patrick"]
#txtdata="I like pizza!"

#filepath="C:\\Users\\USER\\Desktop\\new mac data\\output.txt"
#path should be like this the name of the file .extension and before it, its path if its just written name.txt then it will be written in the same folder in which this code is written


#to create 
#try:
   #with open(file=filepath,mode="x") as file:
     #   file.write(txtdata)
     #   print(f"txt file '{filepath}' was created")
#except FileExistsError:
 #   print("That file already exist!")
#with take cares for us to close the file after we are done
# w is for write and also x but it is for when it is not there or something like that.... and if its already there it will give an error

#now lets try with x and then copy the error to create the code in try


#if it will be 'a' instead of x or w it will add the data to the file already existed by the datat given under 'a' which means append
#to add the data in the new line when appending we can add new line character 
#try:
    #with open(file=filepath,mode="a") as file:
        #now we can directly write the list we need to iterate over by forming something like a loop
       # for employee in employees:
        #    file.write("\n"+ employee)
      #  print(f"txt file '{filepath}' was created")
#except FileExistsError:
    #print("That file already exist!")

    #lets now modyify this to something related too employyes anem addition


#second is json it is a file made with kwy value pairs.....

#import json

#employee = {
   # "name": "Spongebob",
   # "age": 30,
   # "job": "cook"
#}

#filepath = "C:\\Users\\USER\\Desktop\\new mac data\\output.json"

#try:
  #  with open(filepath, "w") as file:
 #       json.dump(employee, file, indent=4) #dump dictionary ko json me convert karta hai for out put
 #       #to indent each key value pair we wil do the above
  #      print(f"json file '{filepath}' was created")
#except FileExistsError:
 #   print("That file already exists!")

#third is .csv which means comma separated values, best for excel data etc
import json
import csv

employees = [["Name", "Age", "Job"],
             ["Spongebob", 30, "Cook"],
             ["Patrick", 37, "Unemployed"],
             ["Sandy", 27, "Scientist"]]

filepath = "C:\\Users\\USER\\Desktop\\new mac data\\output.csv"

try:
    with open(filepath, "w", newline="") as file:
        writer = csv.writer(file)
#writer is an object it provides methods to writing dtaa with csv files
#butr still we will not get any output we will need to uiterate again
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{filepath}' was created")
except FileExistsError:
    print("That file already exists!")