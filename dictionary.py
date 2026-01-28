#dictionary = a collection of {key:value} pairs
#ordered and changeable. No duplicates
#for eg we are making pairs of countries and capital
capitals={"USA":"washington Dc", "India":"New delhi", "China":"Beijing"}

#to get a particular value of an object we will do like
print(capitals.get("India"))

#this will also be used as boolean but if not there the code will return none and hence be used as false statement and other wise if it is there it will be used as true if used as condition in if else statements
#for eg
if capitals.get("Russsioa"):
    print("That capital does exist")

else:
 print("that capital doesnot exist")

 # to add or edit a value we simply do the following
capitals.update({"germany":"berlin"})
capitals.update({"USA":"detroit"})
print(capitals)
#to remove a key value pair just do the following
capitals.pop("China")
print(capitals)
#to remove the latest value key use popitem as follows
capitals.popitem()
print(capitals)
#to clear the dic. use .clearmethod
#capitals.clear()
#print(capitals)
#to get only the keys we use keys method
key=capitals.keys()
print(key)
# we can use this to iterate too
#to get only the values we use values method
value=capitals.values()
print(value)
#similarly we can iterate over this too
