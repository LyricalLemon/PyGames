from cryptography.fernet import Fernet

def loadKey():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key


'''def writeKey():
    key = Fernet.generate_key()
    with open("key.key", "wb") as keyFile:
        keyFile.write(key)'''

key = loadKey()
fer = Fernet(key)

def view():
    with open('password.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passW = data.split("|")
            print("User: "+user)
            print("Password: "+fer.decrypt(passW.encode()).decode()+"\n")

def add():
    uName = input("Please enter Username: ")
    uPwd = input("Please enter Password: ")
    
    with open('password.txt', 'a') as f:
        f.write(uName + "|"+fer.encrypt(uPwd.encode()).decode()+"\n")
        
while True:
    userChoice = input("Do ya wanna view existing passwords or create a new one mate? (view or add): ")

    if userChoice == "q":
        quit()
    
    elif userChoice == "view":
        view()
    elif userChoice == "add":
        add()
        
    else:
        continue