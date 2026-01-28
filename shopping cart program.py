# Shopping cart program

foods=[]
prices=[]
total=0

while True:
    food=input("Enter a food to buy (q to quit): ")
    if food.lower() == "q":
        #.lower as if someone presses Q
        print("you have exited the program!")
        break
    
    else:
        price=float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)


print("------YOUR CART------")

for food in foods:
    print(food)

for price in prices:
    total=total+price
print("")
print(f"Your total is : ${total}")