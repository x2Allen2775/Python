# collection= single "variable" used to store multiple values
#list =[] ordered and changable. Duplicates OK
# set={} unordered and immutable, but add/ remove Ok. No duplicates 
# tuple=() ordered and unchangable Duplicates Ok faster



#####list
#fruits =["apple", "orange", "banana", "coconut"]
#for any variable to get converted to list set or tuple you put there respective brackets surrounding them
#print(fruits[0])
#but this meaning[number] it only prints the numbered position wala object in the list since list is ordered
# we can use index operators too here


# we can iterate in for loops too
#for x in fruits:
   # print(x)


#print(len(fruits))    it will give the length of the list means the no of objects in the lists
#print("apple" in fruits)
#this is a boolean function mind it


# change any value/ text in the list
#fruits[0]="pineapple"
#print(fruits)
# to add an element at the end of the loop use append method
#fruits.append("pineapple")
#print(fruits)
# to remove usee remove method

#fruits.remove("apple")
#print(fruits)

# to insert at an specific place any value we use
#for eg
#fruits.insert(2,"pineapple")
#print(fruits)
#to sort the list in aplhabetical order we use sort method
#fruits.sort()
#print(fruits) 
#mind it if any thing is capitalize will be sortd first no mater the lower case one is before it in aplhabetical order
#to reverse the list
#fruits.reverse()
#print(fruits)

#to clear the list use clear function
#fruits.clear()
#print(fruits)

# to get index of an object in the list
#print(fruits.index("coconut"))

# to count how many of the duplicates are there
#just use
#print(fruits.count("banana"))




#####sets
#fruits ={"apple", "orange", "banana", "coconut"}
#print(fruits)
#this means sets me print karte samay bhi random ass order se print hoga since its unordered
#indexing in sets is inoperable as it is unordered
#butr we can add or remove by using . add("") or .remove("")
#fruits.pop() this will remove the first object that comes but it will be random
#fruits.clear()   again it will clear all the object just like it did in list

#even if we have same two values in the set it will count them only once 



###tuple
# it has count and index function
#we can find length similarly
# and also print("pineapple" in fruits)   ((boolean))
fruits =("apple", "orange", "banana", "coconut")

print(fruits.count("coconut"))
#to count no of coconuts in tuple
#we can iterate on tuple too
for x in fruits:
    print(x)