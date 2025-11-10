import random

print("WELCOME TO PiG!! - PIGS iN GREED!!")
print("to start please roll the dice, rolling a 1 will end the game"+"\n"+"but everything else will add to your current score!")
print("The first Piggyy to 69 points WINSS!!"+"\n")

totalPoints = 0
winningPoints = 69

def roll():
    diceRoll = random.randint(1, 6)
    return diceRoll

while True:
    userChoice = input("So you wanna roll? Or give up it up Pussyy?? - (type roll or fold): ")
    if(userChoice == "roll"):
        roll()
        userRoll = roll()
        totalPoints += userRoll
        print("you rolled a: "+str(userRoll)+" , totalPoints = "+str(totalPoints))
        if(userRoll == 1 and totalPoints == winningPoints):
            print("YOU WON!! HOLY SHIT..")
        elif(userRoll == 1 and totalPoints != winningPoints):
            print("HAA LOSER!! YOU LOSE BAHAAHAA")
            quit()
    elif(userChoice == "fold"):
        if(totalPoints != winningPoints):
            print("LOL NOT ENOUGH POINTS HAHAAA!!")
            quit()
        else:
            print("PFF GG ig..")