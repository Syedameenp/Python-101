import random

choices = ("r", "p", "s")
emojis = {"r": "🪨", "p": "📄", "s": "✂️"}

def get_user_choice ():
    while True:
        user_choice = input("Rock, Paper, Scissors (r/p/s): ").lower()
        if user_choice in choices:
            return user_choice
            break
        else:
            print("Invalid input")
            continue

computer_choice = random.choice(choices)

while True:
    user_choice = get_user_choice()
    if user_choice == computer_choice:
        print("Tie!")
    elif (
        (user_choice == "r" and computer_choice == "s") or
        (user_choice == "p" and computer_choice == "r") or
        (user_choice == "s" and computer_choice == "p")):
        print("You win!")
    else:
        print("You lose")


