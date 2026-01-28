#conditional exp = a onle shortcut for the ifelse statements (ternary operators)
#print or assign one of two values based on a condition
#x if condition else y

num=-5
a=5
b=6
print("positive" if num>0 else "Negative")

#basically it is a shortcut to write if else statements
# for eg using modulus to find the number is even or odd

result="Even" if num%2==0 else "odd"
print(result)
maxno= a if a>b else b
print(f"Max no out of a and b is {maxno}")

minno= a if a<b else b

print(f"Min no out of a and b is {minno}")