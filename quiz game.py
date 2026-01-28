#python quiz game


questions=("What age I am?", "What is my name?", "What is my interest?")

options=(("A. 14","B. 15","C. 20 ","D. 18"),("A. Hardik","B. Aditya","C. Moron ","D. Nigga"),("A. Car","B. Biology","C. Mobile ","D. Bitching"))
answers=("D","A","A")
guesses=[]
score=0
questionnum=0


for question in questions:
    print(question)
    for option in options[questionnum]:
        print(option)

    guess=input("Enter(A, B, C, D)").upper()
    guesses.append(guess)
    if guess==answers[questionnum]:
      score+=1
      print("Correct!")
    else:
       print("incorrect")
       print(f"{answers[questionnum]} is the correct answer")
    questionnum=questionnum+1

print("amswers: ",end="")
for answer in answers:
   print(answer, end=" " )
print()
print("guesses: ",end="")
for guess in guesses:
   print(guess, end=" " )
print()
print(f"your score is {score}")