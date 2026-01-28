# random
import random

#let say we are woking to use a dice which has a range from 1 to 6

#so we will use the following function
number= random.randint(1, 6)    #bete bracket ke andar range ayegi jisme se hame random value choose karwani hai
print(number)
low=1
high=100
number = random.randint(low, high)
print(number)
# this tells us that intead of using the actual numers in teh brackket we can use the variable which contains actual numbers
number=random.random()
print(number)

#random.random will pick a random floating number from 0 to 1 range

option=("rock","paper","scissor")
option=random.choice(option)
print(option)
#random.choice(variablename) will choose a random tuple value from the variablename tuple
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
random.shuffle(cards)
print(cards)
#random.shuffle(cards) shuffle karta hai obviously fromm a list or tupple

