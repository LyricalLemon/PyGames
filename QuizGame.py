print("WELCOME to my QUIZ GAME B**CH!!")
print("YA WANNA PLAY KID??")

isPlaying = input("Y/N: ")
if isPlaying != "y":
    quit()
else:
    print("Alrightyyy then... Here we gOO!!")
    counter = 0

q1 = input("What is the abbreviation for the Central Processing Unit: ")
if q1 != "cpu":
    print("Nope DUmbAss!! ITS THE CPU!!")
else:
    counter = counter + 1
    print("NICE ONE! CUrrent Score: ",counter,"/3")


q2 = input("What is the abbreviation for the Graphical Processing Unit: ")
if q2 != "gpu":
    print("Nope DUmbAss!! ITS THE GPU!!")
else:   
    counter = counter + 1
    print("SICK ONE! CUrrent Score: ",counter,"/3")

q3 = input("What is the abbreviation for the Accelerated Processing Unit: ")
if q3 != "apu":
    print("Nope DUmbAss!! ITS THE APU!!")
else:
    counter = counter + 1
    print("POPP OFFFF! CUrrent Score: ",counter,"/3")

if counter == 3: 
    print("YOU PASSEDDD!! \n")
    print("THANKS FOR PLAYING YOU NOW SLIGHTLY DUMBASS B**TCH!!")

else: 
    print("YOUR DUMMBER THAN I THOUGHTTT HAHAA!!! YOU FAIL LOSERRR!!!!!!!")
