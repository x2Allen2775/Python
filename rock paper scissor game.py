import random

options =("rock", "paper","scissors")
running=True



while running:
  computer= random.choice(options)
  player= None

  while player not in options:
        player= input("Enter a choice (rock, paper, scissors): ")

        print(f"Player: {player}")
        print(f"computer: {computer}")

        if player == computer:
            print("It's a tie!")
        elif player == "rock" and computer == "scissors":
            print("You win!")
        elif player == "paper" and computer == "rock":
            print("You win!")
        elif player == "scissors" and computer == "paper":
            print("You win!")
        else:
            print("You lose!")
  
  playagain=input("Play again? (y/n)").lower()
  if not playagain=="y":
      running=False
  if playagain==("y"):
     runnung=True

print("Thanks for playing!")

