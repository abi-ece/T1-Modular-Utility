employees = []

def add_employee(name, employee_id, department):
    employee = {
        "name": name,
        "id": employee_id,
        "department": department
    }

    employees.append(employee)
    print("Employee added successfully!")

def view_employees():
    for employee in employees:
        print(employee)