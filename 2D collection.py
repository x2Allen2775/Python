#2D colection
#list in a list
# tuple in a tuple
#sets in a tuple
fruits=["apple", "orange","banana", "coconut"]
vegetables=["celery","carrots","potatoes"]
meats=["chicken","fish","turkey"]

groceries=[fruits, vegetables, meats]

#now to get an object from the 2d collection we use the matrix anology like 0,0 2.3 etc

print(groceries[0])
# this will print whole list
print(groceries[0][0])
#this will give us a specific object in the whole matrix of the collection [0]-row no. [0]-column no.


#instead of defining the lists first is not necesary we can directly put the lists in the 2d collection
#for eg   groceries=[["apple", "orange","banana", "coconut"], ["celery","carrots","potatoes"], ["chicken","fish","turkey"]]

#if we use only one for loop we will get whole collection instead we should use nested loops to manage easily

for collection in groceries:
    for food in collection:
        print(food,end=" ")

    print()

    #if we need any grid or matrix 2d collection will be perfect