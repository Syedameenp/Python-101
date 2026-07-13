import random

cmp_guess = random.randint (1,100)
print (cmp_guess)
while True:
    try:
        guess = int(input("Enter a number: "))
        if guess > cmp_guess:
            print("Too high")
        elif cmp_guess > guess:
            print("Too low")
        else:
            print("Congratulation! you guessed the number correct")
            break
    except ValueError:
        print("Please a valid number")
