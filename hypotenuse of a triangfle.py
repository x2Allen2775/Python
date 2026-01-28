import math

a=float(input("Pls enter the length any of the two samller sides of the right angled triangle in cms? "))
asq=a**2
b=float(input("Pls enter the length any of the other samller side of the right angled triangle in cms? "))
bsq=b**2
result=math.sqrt(asq+bsq)
print(f"The length of the hypotenuse of the triangle with the provide lengths of the other two sides is {result} cm")