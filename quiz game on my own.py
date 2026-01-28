#python quiz game on my own

ques=("What age I am?", "What is my name?", "What is my interest?")
opts=(("A. 14","B. 15","C. 20 ","D. 18"),("A. Hardik","B. Aditya","C. Moron ","D. Nigga"),("A. Car","B. Biology","C. Mobile ","D. Bitching"))
anss=("D","A","A")
guesses=[]
score=0
queno=0

for x in ques:
    print(x)
    for y in opts[queno]:
        print(y)
    guess=input("Enter A, B, C, D as your ans.").upper()
    guesses.append(guess)
    if guess==anss[queno]:
        score+=1
        print("correct")
    else:
        print("incorrect")
        print(f"Correct ans is {anss[queno]}")
    queno+=1

print("answers ", end="")
for z in anss:
    print(z, end=" ")
print()
print("guesses ", end="")
for d in anss:
    print(d, end=" ")
print()

print(f"Your total score is {score}")