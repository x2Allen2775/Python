#no guessing game
import random
lowestno=1
highestno=100
answer=random.randint(lowestno, highestno)


guesses=0
isrunning= True
#we using is runnung variable as boolean and now as true to use it to end the by changing it to false when the player guessses the correct no
print("Python Number Guessing Game")
print(f"Select a number between{lowestno} and {highestno}")
while isrunning:
    guess=input("Enter Your Guess: ")
    if guess.isdigit():
        guess=int(guess)
        guesses+=1
        if guess< lowestno or guess> highestno:
            print("That number is out of range")
        elif guess< answer:
            print("Too low! Try again!")
        elif guess> answer:
            print("Too high! Try again!")
        else:
            print(f"Correct! The answer was {answer}")
            print(f"number of guess:{guesses}")
            isrunning=False
    else:
        print("Invalid Guess")
        print(f"Select a number between{lowestno} and {highestno}")
