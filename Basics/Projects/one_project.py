import random

MAX_LINES = 3
MAX_BET = 1000
MIN_BET = 10

ROWS = 3
COLS = 3

symbols = {
    "A" : 2,
    "B" : 3,
    "C" : 4,
    "D" : 6
}

# -----------------------------------------------------------

def getslotmachinespin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():    
        for _ in range(symbol_count):
            all_symbols.append(symbols)
    colums = []
    for _ in range(cols):
        column = []
        current_symbol = all_symbols [:]
        for _ in range (rows):
            value = random.choice(all_symbols)
            current_symbol.remove(value)
            colums.append(value)
            colums.appaend(value)

        colums.append(column)
        
    return getslotmachinespin   

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], "|")
            else:
                print(column[row])

# -----------------------------------------------------------

def userdeposit():
    while True:
        amount = (input("Enter you're deposit amount: $"))
        if amount.isdigit():
            amount = int(amount)
            if 0 < amount:
                break
            else:
                print("The amount should be greater then zero")
        else:
            print("Enter your amount")
    return amount

def line():
    while True:
            lines = (input("How many lines do you wanna bet on?: (1-2-3) "))
            if lines.isdigit():
                lines = int(lines)
                if 3 >= lines:
                    break
                else:
                    print("You can't bet on more than 3 line's ")
            else:
                print("Enter how many lines")
    return lines

def bet():
    while True:
            bet = (input("How much do u wanna bet?: $"))
            if bet.isdigit():
                bet = int(bet)
                if MAX_BET > bet > MIN_BET :
                    break
                elif MAX_BET < bet:
                    print("Max bet is $1000 ")
                elif MIN_BET > bet:
                    print("You can't bet less than $100 ")
                else:
                    print("Invalid input")
            else:
                print("Enter how many lines")
    return bet

def gameplay():
    u_deposit = userdeposit()
    u_bet = bet()
    while True:
        u_lines = line()
        user_totalbet = u_bet * u_lines
        if user_totalbet > u_deposit:
            print("Insufficient balance")
        else:
           break 
    print(f"You're total betting is {u_bet} on {u_lines} lines, then total bet is ${user_totalbet}")

    slot = getslotmachinespin(ROWS, COLS, symbols)
    print(slot)

gameplay()

