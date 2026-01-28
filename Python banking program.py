#Python banking program
def showbalance(balance):
    print(f"Your balance is ${balance:.2f}")


def deposit():
    amount=float(input("Enter an amount to be deposited: "))
    if amount <0:
        print("Thats not a valid amount!")
        return 0
     #kyuki fir error ajayega tum function ko kuch de nahi rahe wapis
    
    else:
        return amount

def withdraw(balance):
    amount=float(input("Enter amount to be withdrawn: "))
    if amount> balance:
        print("insufficient funds")
        return 0
    elif amount<0:
     print("Amount must be greater that 0")
     return 0
    else:
      return amount
    
def main():
    balance=0
    isrunning=True

    while isrunning:
        print("Banking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice=input("Enter your choice(1-4): ")

        if choice=='1':
            showbalance(balance)
        elif choice=='2':
            balance +=deposit()
        elif choice=='3':
            balance-=withdraw(balance)
        elif choice=='4':
         isrunning=False
        else:
            print("Please enter a valid input.")
    print("Thankyou! Have a nice day!")   
if __name__=='__main__':
   main()