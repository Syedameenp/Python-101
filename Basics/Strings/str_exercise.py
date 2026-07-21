# validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits
# from idlelib.search import find

username = input("Enter a valid user name: ")
checkalpha = username.isalpha()

if not username.find(" ") == -1:
    print("Username should not contain any spaces")
elif len(username) > 12:
    print("Username should contain less than 12 characters")
elif checkalpha == False:
    print("Username should not contain any digits")
else:
    print(f"Your user name is: {username}")
