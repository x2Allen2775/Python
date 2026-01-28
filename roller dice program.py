#roller dice program
import random

"┌---------┐"
"│         │"
"│         │"
"│         │"
"└---------┘"

diceart={
    1:("┌---------┐",
       "│         │",
       "│    •    │",
       "│         │",
       "└---------┘" ),
    2:("┌---------┐",
       "│         │",
       "│  •   •  │",
       "│         │",
       "└---------┘" ),
    3:("┌---------┐",
       "│       • │",
       "│    •    │",
       "│ •       │",
       "└---------┘" ),
    4:("┌---------┐",
       "│ •     • │",
       "│         │",
       "│ •     • │",
       "└---------┘" ),
    5:("┌---------┐",
       "│ •     • │",
       "│    •    │",
       "│ •     • │",
       "└---------┘" ),
    6:("┌---------┐",
       "│ •     • │",
       "│ •     • │",
       "│ •     • │",
       "└---------┘" ) 
    
    }

dice=[]
total=0
numdice=int(input("How many dice?: "))
for die in range(numdice):
 dice.append(random.randint(1, 6))

for die in range(numdice):
 for line in diceart.get(dice[die]):
  print(line)
for die in dice:
 total+= die
print(f"total: {total}")