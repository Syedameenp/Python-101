from asyncio import tasks


def todolist():
    todo = []
    total_task = int(input("Enter no of tasks: "))
    for i in range(1,total_task+1):
        user_task = input(f"{i}.Enter task: ")
        todo.append(user_task)

    print(f"Todays tasks are: {tasks}")

todolist()

# while True:
#     coommand = int(input("Do you want to\n1.Add new task\n2.Update\n3.Delete\n4.View\n5.Exit\n"))
#     if coommand == 1:
#         new_task = input("Enter new task: ")
#         task.append(new_task)
#         print(f"Task added\nTodays tasks are: {tasks}")
#     elif coommand == 2:
#         update_task = input("Which task would you like to update? ")
#         if update_task in task:
#             new_update_task = input("Enter updated task: ")
#             ind = task.index(update_task)
#             task[ind] = new_update_task
#             print(f"Task updated\nTodays tasks are: {task}")




