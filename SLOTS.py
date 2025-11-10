import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbolCount = {
    "*": 15,
    "%": 12,
    "$": 9,
    "@": 6
}

symbolValue = {
    "*": 2,
    "%": 5,
    "$": 7,
    "@": 9
}

def getWinnings(columns, lines, bet, values):
    winnings = 0
    winningLines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbolToCheck = column[line]
            if symbol != symbolToCheck:
                break
        else:
            winnings += values[symbol] * bet
            winningLines.append(line + 1)
            
    return winnings, winningLines
            
def getSlots(rows, cols, symbols):
    allSymbols = []
    for symbol, symbolCount in symbols.items():
        for _ in range(symbolCount):
            allSymbols.append(symbol)
            
    columns = []
    for _ in range(cols):
        column = []
        currentSymbols = allSymbols[:]
        for _ in range(rows):
            value = random.choice(currentSymbols)
            currentSymbols.remove(value)
            column.append(value)
            
        columns.append(column)
    return columns

def displaySlots(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print("[",column[row],"] ", end="")
            else:
                print("[",column[row],"] ", end="")
        print()
    print()
    
    
def deposit():
    while True:
        deposit = input("Enter Deposit: £")
        if deposit.isdigit() == True:
            deposit = int(deposit)
            if deposit > 0:
                return deposit
            else:
                print("Deposit MUST BE £1 or Greater!!")
                continue
        else:
            print("Please enter a number!")
            continue
        
def getNumOfLines():
    while True:
        bettingLines = input("how many lines you want to bet? (1 - "+str(MAX_LINES)+"): ")
        if bettingLines.isdigit() == True:
            bettingLines = int(bettingLines)
            if 1 <= bettingLines <= MAX_LINES:
                return bettingLines
            else:
                print("Can't bet on less than 1 or more than 3 Lines!!")
                continue
        else:
            print("Please enter a number between 1 and "+str(MAX_LINES)+" BASTARDDD!!")
            continue
        
def getBet():
    while True:
        Bet = input("What would you like to bet on every line: £")
        if Bet.isdigit() == True:
            Bet = int(Bet)
            if MIN_BET<= Bet <= MAX_BET:
                return Bet
            else:
                print(f"BET MUST BE £{MIN_BET} TO £{MAX_BET} BAKA!!!")
                continue
        else:
            print("ENTER A FUKING NUMBER FOOOL!!")
            continue

def main():
    balance = deposit()
    lines = getNumOfLines()
    while True:  
        bet = getBet()
        totalBet =  bet * lines
        if totalBet > balance:
            print("You cannot bet more than you deposited")
            print(f"Current Bet: {totalBet}")
            print(f"Current Balance: {balance}")
        else:
            break
    print(f"Deposit: £{balance}")
    print(f"Your Bet: £{bet} on {lines} lines huh..?")
    print(f"Total bet is: £{totalBet}","\n")
    
    print("SPINNINGG SLOTSSS! AND BOOOOMMM!!","\n")
    retry = True
    while retry != False:
        slots = getSlots(ROWS, COLS, symbolCount)
        displaySlots(slots)
        totalWinnings, winningLines = getWinnings(slots, lines, bet, symbolValue)
        print("So.. you won:",totalWinnings,"lines")
        print(f"You won on lines: ", *winningLines)
        reRoll = input("Wanna go again ?? (y/n): ")
        print()
        if reRoll != "y":
            retry = False
main()