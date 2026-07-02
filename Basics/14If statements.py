# user_sex = (input("whats your gender: "))
#
# if user_sex =="Male":
#     print("You are Male.")
#
# if user_sex =="Female":
#     print("You are Female.")


# is_male = False
#
# if is_male:
#     print("You are male.")
#
# else:
#     print("You are not male.")

is_male = False
is_tall = False

if is_male and is_tall:
    print("You are a tall male")
elif is_male and not (is_tall):
    print("You are a short male")
elif not(is_male) and is_tall:
    print("You are not a male but are tall")
else:
    print("You are not a male and not tall")