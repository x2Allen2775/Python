# python file detection


#for detecting reading writing files we have to import os module
import os


filepath="C:\\Users\\USER\\Desktop\\new mac data\\stuff\\test.txt"
#stuff/test.txt
#for writing file paths we can use both relative or actual lets first see the first
#file path ke sath file extension bhi sahi hona chahiye
#kabhi kabhi kisi folder me hota hai file to folder ka naam specifically bhi dalna padhta hai in my opinion we should then use the actual path which can be found out from properties and as we use python put double backlash when ever there is one
#or use the forwar slash


if os.path.exists(filepath):
    #this is a boolean argument
    print(f"the location '{filepath}' exists")

    #there is a function to check if the asked file is a file or not a directory
    if os.path.isfile(filepath):
        print("That is a file")
    elif os.path.isdir(filepath):
        print("that is a directory")
        #isdir is to check if its a folder/directory
else:
    print("That location dosnt exist")