#calculator project
# we will first ask for the operators then the following two nos
operator= input("Which operator would you like to use... Type + for addition, Type - for subtraction, Type * for multiplication, Type / for division")
firstno= float(input("Pls enter the first number for the use of calculator"))
secondno=float(input("Pls enter the second number for th use of calculator"))

if operator=="+":
    resultplus=firstno+secondno
    resultplus=round(resultplus, 2)
    print(resultplus)

elif operator=="-":
   resultminus=firstno-secondno
   resultminus=round(resultminus, 2)

elif operator=="*":
    resultmultiplication=firstno*secondno
    resultmultiplication=round(resultmultiplication, 2)
    print(resultmultiplication)

elif operator=="/":
    resultdivision=firstno/secondno
    resultdivision=round(resultdivision, 2)
    
    print(resultdivision)

else:
    print("You fuckin moron enter operator from the given 4 only this is not a subjective exam")
