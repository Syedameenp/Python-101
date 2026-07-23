user_expense = input("Add Your Expense for toady: ")
user_dayof_expense = input("What's the date: ")

new_file = open(user_dayof_expense, "w")
new_file.write(user_expense)
print(f"Your expense was: {new_file.readlines()}")

 