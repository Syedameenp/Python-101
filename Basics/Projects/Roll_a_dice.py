import random

user_play_time_start = 0
user_play_time = int(input("How many time's do you wanna roll the dice?: "))
game_play = 0

while True:
    game = input("Do you wanna Roll a dice (y/n): ").lower()
    user_play_time_start += 1
    if user_play_time_start == user_play_time :
        print("your time is up")
    if game == "y" :
        dice1 = random.randint(1,6)
        dice2 = random.randint(1, 6)
        print(f"Your dice is ({dice1, dice2})")
        game_play += 1
        print (f"{game_play} time played")
    elif game == "n":
        print("Thank you")
        break
    else :
        print("Invalid input")
