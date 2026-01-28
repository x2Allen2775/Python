item=input("What item would you like to buy?: ")
price=float(input("Pls enter the price of the item you have entered in ₹: "))
quantity=int(input("Pls enter the quantity of the item/s: "))
total = price*quantity

print(f"You have bought {item} x {quantity} item/s.")
print(f"Your total is ₹{total}")
