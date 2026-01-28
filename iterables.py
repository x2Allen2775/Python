#iterables= an object/collection that can return its elements one at a time allowing it to be iterrated over in a loop


#list---
#numbers=[1,2,3,4,5]
#for number in numbers:
    #print(number)


#Set----
#fruits={"apple","orange","banana","coconut"}
#for fruit in fruits:
 #   print(fruit)

#string------
#name="bitchless nigga"
#for character in name:
    #print(character, end=" ")


#dictionary----

mydic={"A":1,"B":2,"C":3}
for key in mydic.keys():
    print(key)
    #for keys

mydic={"A":1,"B":2,"C":3}
for value in mydic.values():
    print(value)
    #for values

mydic={"A":1,"B":2,"C":3}
for value, key in mydic.items():
    print(value, key)
    #for valuesand keys 