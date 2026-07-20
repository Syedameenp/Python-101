# validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter a valid user name: ")

space = " "
count = username.count("")
digits = ("1","2")

if space in username:
    print("Username should not contain any spaces")
elif count > 12:
    print ("Username should contain less than 12 characters")
elif digits in username:
    print("Username should not contain any digits")
else:
    print(f"Your user name is: {username}")