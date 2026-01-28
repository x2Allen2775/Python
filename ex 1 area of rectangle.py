print("Hi! How are you... Welcome to my new project where I will help you find area of a rectangle!")
length=float(input("Pls enter your measured Length of the rectangle."))
print(f"The entered length of your rectangle is {length}.")
breadth=float(input("Pls enter your measured Breadth of the rectangle."))
print(f"The entered breadth of your rectangle is {breadth}.")
area= length*breadth
print(f"Your required area from provided length and breadth is {area}")
start=input("Pls enter anything to start again")
start=bool(start)
if start:
  print("Hi! How are you... Welcome to my new project where I will help you find area of a rectangle!")
  length=float(input("Pls enter your measured Length of the rectangle."))
  print(f"The entered length of your rectangle is {length}.")
  breadth=float(input("Pls enter your measured Breadth of the rectangle."))
  print(f"The entered breadth of your rectangle is {breadth}.")
  area= length*breadth
  print(f"Your required area from provided length and breadth is {area}")
  start=input("Pls enter anything to start again or else just press enter")
else:
 print("Thanks for using the area calculator")
###############indentation is most important in python here my only mistake was not putting indentation in if else loop.....
### using float instead of int will be more aqurate....

