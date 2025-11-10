import random

userWins = 0
comWins = 0
options = ["jun","ken","pon"]

print("WELCOME TO JUN KEN PON aka ROCK PAPER SCISSORS BI*CH!!!")
# userChoice = input("Tell me Boi -> JUN KEN OR PON?? (q to quit btw): ").lower

while True:
    userChoice = input("(q to quit) - TYPE -> JUN, KEN or PON: ")
    if userChoice == "q":
        quit()
    if userChoice not in options:
        continue
    
    randNum = random.randint(0, 2) #jun = 0, ken = 1, pon = 2
    compChoice = options[randNum]
    
    print("COMPUTER PICKED: "+compChoice)
    
    if userChoice == "jun" and compChoice == "ken":
        comWins+=1
        print("YOU LOSE BI*CH - Computer Wins: ",comWins)
    
    elif userChoice == "ken" and compChoice == "pon":
        comWins+=1
        print("BOOHOO YOU LOST!! - Computer Wins: ",comWins)
        
    elif userChoice == "pon" and compChoice == "jun":
        comWins+=1
        print("YOU SUCKK ASS MANN.. - Computer Wins: ",comWins)
        
    elif userChoice == compChoice:
        continue
    else:
        userWins+=1
        print("AIGHTT FINE YOU WINN little SHITT!! - User Wins: ",userWins)