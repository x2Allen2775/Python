#python slot machine game
import random

def spinrow():
    symbols=['🍒','🍉','🍋','🔔','⭐']
    result=[]
    return [random.choice(symbols) for symbol in range(3)]
#symbol ki jagah _ bhi use kar sakte hai means(for every iteration in range 3 return random.choice.(symbols))
def printrow(row):
    print("************")
    print("|".join(row)) #.join(variablename) join karta hai every iterable in the list with the thing u wanted to join with
    print("************")
    

def getpayout(row, bet):
    if row[0]==row[1]==row[2]:
        if row[0]=='🍒':
         return  bet*3
        elif row[0]=='🍉':
         return  bet*4
        elif row[0]=='🍋': #row ki index 0 se 2 kuch bhi le sakte kyuki sab same hai
         return  bet*5
        elif row[0]=='🔔':
         return  bet*6
        elif row[0]=='⭐':
         return  bet*7
    return 0
    

def main():
    balance=100

    print("***********************")
    print("WELCOME TO PYTHON SLOTS")
    print("Symbol: 🍒 🍉 🍋 🔔 ⭐")
    print("***********************") 
    while balance >0:
        print(f"Current balance: ${balance}")
        bet=input("Place your bet amount: ")
        if not bet.isdigit():
            print("Pls enter a valid number")
            continue

        bet=int(bet)
        if bet>balance:
            print("Insuffisient funds")
            continue
        if bet <=0:
            print("bet must be greater than 0")
            continue
        balance-=bet
        row=spinrow()
        print("Spinning...\n") #\n is the new line character means agli line se start karega agla code
        printrow(row)
        payout=getpayout(row, bet)
        if payout>0:
           print(f"you won${payout}")
        else:
           print("Sorry you lost this round")
        balance+=payout
        playagain=input("Do you want to spin again? (Y/N)").upper()
        if playagain !='Y':
          #!= means does not ==""          
          break
    print("********************************************")
    print(f"game Over! your final balance is ${balance}")
    print("********************************************")





if __name__ =='__main__':
    main()
