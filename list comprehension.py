#list comprehension= a concise way to create lists in python
#compact and easier to read than traditional loops
#[expression for value in iterable if condition]


#traditional for loops example of multiplying a no to 2
#doubles=[]
#for x in range(1,11):
    #doubles.append(x*2)

#print(doubles)

#now thru list comprehension

#doubles=[x*2 for x in range(1,11)]
#print(doubles)

#another example
fruits=["apple","ornge","banana","coconut"]
fruits=[fruit.upper() for fruit in fruits]
print(fruits)

#fruits ki jagah puri list bhi likh sakte hai
#now lets understand with condition
numbers=[1,-2,3,-4,5,-6]
positive=[num for num in numbers if num>=0]
negative=[num for num in numbers if num <0]

print(negative)