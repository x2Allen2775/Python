print("Hi there! Today we are playing the game of MADLIBS. You need to enter some words according to your understanding as the story goes. Lets start this interesting game")
name=input("One day,(name).....")
adj=input(" woke up feeling very(adjective).....")
place=input(" They looked outside the window and saw that it was raining in(place).....")
animal=input("!Suddenly, a giant (animal).....")
verb=input(" appeared and(verb).....")
#my mistake was verb ko string ban diya tha na ki input
food=input(f" across the street. Shocked but curious, {name} grabbed a (food).....")
sound=input(" and followed it. Out of nowhere, the animal turned around and said,(sound).....")
print(f"! And that's when {name} knew it was going to be a very strange day.")


print("Your Final Story is as follows....")
print(f"One day, {name} woke up feeling very {adj}. They looked outside the window and saw that it was raining in {place}! Suddenly, a giant {animal} appeared and {verb} across the street. Shocked but curious, {name} grabbed a {food} and followed it. Out of nowhere, the animal turned around and said, {sound}! And that's when {name} knew it was going to be a very strange day.")
