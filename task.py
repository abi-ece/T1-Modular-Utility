
tasks = []

def add_task(employee_name, task_name):
    task = {
        "employee": employee_name,
        "task": task_name,
        "status": "Pending"
    }

    tasks.append(task)
    print("Task assigned successfully!")


def view_tasks():
    if not tasks:
        print("No tasks available!")
    else:
        for task in tasks:
            print(task)


def update_task(employee_name, new_status):
    for task in tasks:
        if task["employee"] == employee_name:
            task["status"] = new_status
            print("Task status updated!")
            return

    print("Employee task not found!")
