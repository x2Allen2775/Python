#python reading files(.txt,.jason,.csv)
#.txt
#filepath="C:\\Users\\USER\Desktop\\new mac data\\output.txt"


#try:
    #with open(filepath, "r") as file:
        #r is to read
     #   content=file.read()
     #   print(content)
#except FileNotFoundError:
    #print("that file was not found.")
#for instance agar mene jiss file ko read karna chaha vo security ki wajah se control nahi de pari hai to uss chakkar me permission denied ka error aaata hai 
#except PermissionError:
 #   print("The file is not accessible due to no permitted use.")


#.json
#import json
#filepath="C:\\Users\\USER\Desktop\\new mac data\\output.json"
#try:
  # with open(filepath, "r") as file:
        #r is to read
    #    content=json.load(file)
    #    print(content["name"])
#except FileNotFoundError:
  #  print("that file was not found.")
#for instance agar mene jiss file ko read karna chaha vo security ki wajah se control nahi de pari hai to uss chakkar me permission denied ka error aaata hai 
#except PermissionError:
#    print("The file is not accessible due to no permitted use.")


    #.csv
import csv
filepath="C:\\Users\\USER\Desktop\\new mac data\\output.csv"
try:
    with open(filepath, "r") as file:
        #r is to read
        content=csv.reader(file)
        for line in content:
            print(line[0])
       # print(content) this will only give memory address
except FileNotFoundError:
    print("that file was not found.")
#for instance agar mene jiss file ko read karna chaha vo security ki wajah se control nahi de pari hai to uss chakkar me permission denied ka error aaata hai 
except PermissionError:
    print("The file is not accessible due to no permitted use.")