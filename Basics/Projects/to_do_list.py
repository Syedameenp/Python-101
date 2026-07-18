def todolist():
    tasks = []
    total_task = int(input("Enter no of tasks: "))
    for i in range(1,total_task+1):
        user_task = input(f"{i}.Enter task: ")
        tasks.append(user_task)

    print(f"Todays tasks are: {tasks}")


    while True:
        coommand = int(input("Do you want to\n1.Add new task\n2.Update\n3.Delete\n4.View\n5.Exit\n"))
        if coommand == 1:
            new_task = input("Enter new task: ")
            tasks.append(new_task)
            print(f"Task added\nTodays tasks are: {tasks}")
        elif coommand == 2:
            update_task = input("Which task would you like to update? ")
            if update_task in tasks:
                new_update_task = input("Enter updated task: ")
                ind = tasks.index(update_task)
                tasks[ind] = new_update_task
                print(f"Task updated\nTodays tasks are: {tasks}")
        elif coommand == 3:
            delete_task = input("Which task would you like to delete? ")
            if delete_task in tasks:
                tasks.remove(delete_task)
                print(f"Task deleted\nTodays tasks are: {tasks}")
        elif coommand == 4:
            print(f"You're task's for the day are: {tasks}")
        elif coommand == 5:
            break
        else:
            print("Invalid option")

todolist()

