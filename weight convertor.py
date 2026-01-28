#python weight convertor

weight = float(input("Pls enter the value of the weight."))
unit = input("Is it in Kgs or Pounds? (K/P)")

if unit=="K":
    weight=weight*2.20462
    weight=round(weight, 2)
    print(f"The given weight in pounds is {weight}")

elif unit=="P":
     weight=weight*0.453592
     weight=round(weight, 2)
     print(f"The given weight in pounds is {weight}")

else:
      print("You fucking moron give a suitable unit....")