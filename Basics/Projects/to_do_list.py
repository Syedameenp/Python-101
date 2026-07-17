def todolist():
    tasks = []
    total_task = int(input("Enter no of tasks: "))
    for i in range(1,total_task+1):
        user_task = input(f"{i}.Enter task: ")
        tasks.append(user_task)

    print(f"Todays tasks are: {tasks}")

todolist()