# nested loop=a loop in another loop (outer, inner)
#outer loop:
#  inner loop:

# for eg if i need to repeat a certain loop 3 times i would use

#for x in range(3):
 # for y in range (1, 10):
  # print(y, end="")
  #print("")
   #,end="" means har ek character ke baad "" lagake agla character agar space likhte to spaces aajate har ek ke baad or kuch or likhte to vo ajata and this helps to put all this in a single line
#print("") isliye likha kyuki har ek loop ke baad usne ek imaginarly line type kari then aage bhada

row=int(input("Pls enter the no of characters should be in a coloumn "))
column=int(input("Pls enter the no of characters should be in a row "))
character=input("Pls enter the character should be used in it")
for x in range(row):
  for y in range (column):
   print(character, end="")
  print("")
