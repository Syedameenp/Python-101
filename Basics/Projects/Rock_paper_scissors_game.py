import random

choices = ("r", "p", "s")
emojis = {"r" : "🪨", "p" : "📄", "s" : "✂️"}
user_choice = input("Rock, Paper, Scissors (r/p/s): ")
computer_choice = random.choice(choices)

while True:
    if user_choice ==  computer_choice:
        print("Tie!")
    elif user_choice == "r" and computer_choice == "s":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print ("you win")
    elif user_choice == "p" and computer_choice == "s":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print("you lose")
    elif user_choice == "s" and computer_choice == "p":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print("you win")
    elif user_choice == "r" and computer_choice == "p":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print("you lose")
    elif user_choice == "p" and computer_choice == "r":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print("you lose")
    elif user_choice == "s" and computer_choice == "r":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print("you lose")
    elif user_choice == "r" and computer_choice == "s":
        print(f"You gave {emojis[user_choice]} ")
        print(f"Computer gave {emojis[computer_choice]} ")
        print("you win")
    else :
        print("Invalid input")