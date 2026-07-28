# Todo list application
todos = []

def add_todo(todo):
    todos.append(todo)

def remove_todo(todo):
    todos.remove(todo)

def list_todos():
    for todo in todos:
        print(todo)

user_input = input("Enter a todo item (or type 'exit' to quit or 'add' to add a new item or 'remove' to remove an item or 'list' to list all items): ")
while True:
    if user_input.lower() == 'add':
        todo = input("Enter the todo item to add: \n if ur done type 'exit': ")
        if todo.lower() == 'exit':
            break
        add_todo(todo)
    elif user_input.lower() == 'remove':
        todo = input("Enter the todo item to remove: ")
        remove_todo(todo)
    elif user_input.lower() == 'list':
        list_todos()
    elif user_input.lower() == 'exit':
        break
    else:
        print("Invalid input. Please try again.")
list_todos()