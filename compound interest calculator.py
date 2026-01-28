# python compound interest calculator

principle=0
rate=0
time=0
principle=float(input("Pls enter required principle amt in rupees: "))

while not principle >0:
    print("Pls enter a valid principle.")
    principle=int(input("Pls enter required principle amt: "))

print(f"You have entered the sum of {principle}")
rate=float(input("Pls enter you rate: "))


while not rate>0:
    print("pls enter an appropriatre rate.")
    rate=float(input("Pls enter you rate: "))
print(f"You have enetered a rate of {rate} percent")

time=input("Pls enter your required time period in years")

while not time>0 :
    print("pls enter an appropriatre time period.")
    time=int(input("Pls enter your required time period in years"))

print(f"You have enetered a time period of {time} years")

result=pow((principle*(1+rate/100)), time)

print(f"Your final amount sums upto {result:.2f} for time period of {time} years with interest rate of {rate} percent and with initial amount of {principle} rupees.")
