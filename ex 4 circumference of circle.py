import math


radius=float(input("Pls enter the radius in cms.: "))

result=2*math.pi*radius
result=round(result, 2)
print(f"The circumference of the circle with the provided radius is {result} cms")
# mistake f string nahi banayi thi
# we can round our result till how many points we like by doing the following
#result=round(result, 2)