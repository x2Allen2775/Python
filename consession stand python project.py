# consession stand python project

menu={"Pizza":25,"Cold Drink":10,"Popcorn":7}
cart=[]
total=0
print("Welcome to the consession stand for your movie. Choose your items to buy.")
print("----------Menu----------")

#now we are going to iterate from the dictionary
for key, value in menu.items():
    print(f"{key:10}: ${value}")
print("------------------------")
while True:
    food=input("Select an item (q to quit)")
    if food=="q".lower():
        break
    elif menu.get(food) is not None:
        cart.append(food)
    
print("---------Your order---------")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")
print()
print(f"Total is : ${total:.2f}")