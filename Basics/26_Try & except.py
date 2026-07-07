try:
    value = 10/0
    print = int(input("enter a number: "))
except ZeroDivisionError:
        print("Division by 0 not possible")
except ValueError:
        print("Invalid entry")