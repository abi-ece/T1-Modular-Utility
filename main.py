
import employee
import task

while True:
    print("\n--- Employee Task Management ---")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Assign Task")
    print("4. View Tasks")
    print("5. Update Task Status")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter employee name: ")
        emp_id = input("Enter employee ID: ")
        department = input("Enter department: ")

        employee.add_employee(name, emp_id, department)

    elif choice == "2":
        employee.view_employees()

    elif choice == "3":
        name = input("Enter employee name: ")
        task_name = input("Enter task: ")

        task.add_task(name, task_name)

    elif choice == "4":
        task.view_tasks()

    elif choice == "5":
        name = input("Enter employee name: ")
        status = input("Enter new status (Pending/Completed): ")

        task.update_task(name, status)

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
