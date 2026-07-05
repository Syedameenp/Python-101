secret_word = "Happy"
print("Hint: When do you smile, Note: You have Only 3 limits")
answer = ""
limit = 0


while answer !=secret_word and limit < 3:
    limit = limit + 1
    answer = input("Guess the word: ")
    if limit == 3 and answer == secret_word:
        print("Correct")
    if answer != secret_word:
        print(f"Wrong you have {3 - limit} limits left")

if limit>3:
        print("Out of limit")

