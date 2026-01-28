name = input("Enter your full name: ")
result= len(name)
#len() function gives us the length of the string means the no of characters in the string mind it it also includes the no of spaces between the name

print (result)

results= name.find("S")
#name.find means .find gives the postion of the character == which is asked in double inverted commas
#mind it it indexes from 0 not 1

print (results)

resultsrev=name.rfind("i")
print(resultsrev)
# .rfind gives the pos from right means last occurence of the character asked

# .capitalize() makes the first letter of the string capital
#.upper() makes the whole string capital

# for eg

cap=name.capitalize()
print(cap)

capall=name.upper()
print(capall)
#similarly there is .lower()

#.isdigit() is a bollean variable which gives only true and false ans means if the variable contains only digits then only it will give true and if its either digits or combination of both it will still give false

resultdig=name.isdigit()
print(resultdig)
#.isalpha() is a function which is also a boolean that is if it only contains alphabets then it will return true other wise false, but it gives false even when it has spaces between them
resultalp=name.isalpha()
print(resultalp)

# .count() functions returns the value of no of time a character which we asked in ("") is there in the variable

#for eg

resultcount=name.count("i")
print(resultcount)
# it also takes characters like !@#$%&()- etc

# .replace("x","y")  it replaces all the x with y and vice versa

#for eg
resultreplace=name.replace("h", "s")
print(resultreplace)






# type print(help(str)) to print all the other functions we can use with strings
print(help(str))