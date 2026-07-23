try:
    user_input = int(input("Enter a Number: "))
    division  =  10/user_input
except ZeroDivisionError:
    print("You can't divide by zero you IDIOT!")
except ValueError:
    print("Enter a number.")
except Exception:
    print("Somthing went worng.")
finally:
    print("Try harder")
