import random

randNum = random.randint(0, 100)
guesses = 0

print("WELCOME TO THE FUKED UP NUMBER GUESSING GAME!!")
print("Guess a number from 0 to 100 and win a PRIZE!!!")
guess = input("Go on Son, what's the first number gunna be: ")
if guess.isdigit():
    guess = int(guess)
else:
    print("TYPE A NUMBER DUMBASSS!!")
    while guess.isdigit() == False:
         guess = input("Try Again Mate: ")

guess = int(guess)

while guess != randNum:
        if guess < randNum:
            guesses += 1
            print("Bit Higher Mate!!\n")
            guess = input("Go again: ")
            guess = int(guess)
        else:
            guesses += 1 
            print("Tad bit lower Matie!\n")
            guess = input("Again now: ")
            guess = int(guess)


print("BAHAHAHAA YOU GOT IT IN",guesses+1,"GUESSESS!!")