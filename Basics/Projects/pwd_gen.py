'''
this is a simple version
'''
# import random

# char = ("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM1234567890!@#$%^&*_-+")
# numberofchar = int (input("how many char do you need: "))
# pwd=""
# for i in range(numberofchar):
#     pwd +=random.choice(char)
# print(pwd)

import random
import string
from shlex import join

def gen_pwd():
    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digit = string.digits
    symbol = string.punctuation
    combine = upper + lower + digit + symbol
    try:
        ask_pwd_len = int(input("Enter the length of the password: "))
    except:
        print("Invalid input")
    mix_char = random.sample(combine,ask_pwd_len)
    pwd = "".join(mix_char)
    print(pwd)

gen_pwd()