'''
This is an expense tracker app:
    1. Add expense
    2. view
    3. remove
    4. update
    5. exit
'''
from operator import index
def user_expense():
    m_expense = []
    m_date = []
    m_description = []
    print("This is an expense tracker app ")

    while True:
        command = int(input("1. Add Expence\n2. View\n3. Update\n4. Exit\n"))
        if command == 1:
            user_expense = int(input("Add your Expence: "))
            m_expense.append(user_expense)
            date = input("Enter date: ")
            m_date.append(date)
            description = input("Enter description: ")
            m_description.append(description)
        elif command == 2:
            print(m_date, m_description, m_expense)
        elif command == 3:
            print(m_expense, m_date, m_description)
            user_update = input("Enter the expense which u wanna update: ")
            if user_update in m_expense:
                new_update = input("Enter new expense: ")
                ind =m_expense.index(user_update)
                m_expense[ind] = new_update
                print(f"new task updated {new_update}")

        elif command == 4:
            break
        else:
            print("Invalid input")

user_expense()
