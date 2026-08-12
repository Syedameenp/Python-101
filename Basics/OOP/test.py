# Create Account class with 2 attributes - balance & account no.
# Create methods for debit, credit & printing the balance.

class Account:
    def __init__(self, balance, account_no):
        self.balance = balance
        self.account_no = account_no

    def credit (self):
        user_balance = 0
        while True:
            user_input = int(input("Enetr amount: "))
            if int(user_input):
                self.balance = self.balance + user_input
                print("Amount has been credited")
                break
            elif int(user_input):
                False
                print("enter a amount")
            else:
                print("Invalid input")
        print(f"Your balance is: {self.balance}")

    def debit (self):
            user_balance = 0
            while True:
                user_input_d = int(input("Enetr amount: "))
                if int(user_input_d):
                    self.balance = self.balance - user_input_d
                    print("Amount has been debited")
                    break
                elif user_input_d > self.balance:
                    print("insufficient balance")
                elif int(user_input_d):
                    False
                    print("enter a amount")
                else:
                    print("Invalid input")
            print(f"Your balance is: {self.balance}")

user_acc_status = Account(2500, 4242507894)
while True:
    user_acc_input = input("Do you wanna credit: C \n Do you wanna debit: D \n Do you wanna view balance: B \n Do you wanna exit: E \n Enter your choice: ").lower()
    if user_acc_status:
        if user_acc_input == "c":
            user_acc_status.credit()
        elif user_acc_input == "d":
            user_acc_status.debit()
        elif user_acc_input == "b":
            print(f"Your balance is: {user_acc_status.balance}")
        elif user_acc_input == "e":
            print("Thank you for banking with us")
            break
        else:
            print("Invalid input")  