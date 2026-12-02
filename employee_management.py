"""Simplified Employee Management System.

Employees are stored in a dictionary keyed by employee ID.
"""

employees = {
    101: {"name": "Satya", "age": 27, "department": "HR", "salary": 50000},
    102: {"name": "Aman", "age": 31, "department": "Engineering", "salary": 75000},
    103: {"name": "Priya", "age": 24, "department": "Finance", "salary": 62000},
}


def read_int(prompt):
    """Read an integer, asking again until the input is valid."""
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Please enter a whole number.")


def read_text(prompt):
    """Read a non-empty line of text."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


def add_employee():
    """Add a new employee. The employee ID must not already exist."""
    while True:
        emp_id = read_int("Enter employee ID: ")
        if emp_id in employees:
            print("That employee ID already exists. Enter a new ID.")
            continue
        break

    name = read_text("Enter employee name: ")
    age = read_int("Enter employee age: ")
    department = read_text("Enter employee department: ")
    salary = read_int("Enter employee salary: ")

    employees[emp_id] = {
        "name": name,
        "age": age,
        "department": department,
        "salary": salary,
    }
    print(f"Employee {emp_id} was successfully added.")


def view_employees():
    """Print every employee in a table, or a message when the dictionary is empty."""
    if not employees:
        print("No employees available.")
        return

    print(f"{'ID':<8}{'Name':<20}{'Age':<8}{'Department':<18}{'Salary':<12}")
    print("-" * 66)
    for emp_id in sorted(employees):
        person = employees[emp_id]
        print(
            f"{emp_id:<8}{person['name']:<20}{person['age']:<8}"
            f"{person['department']:<18}{person['salary']:<12}"
        )


def search_employee():
    """Show one employee by ID, or report that the ID is missing."""
    emp_id = read_int("Enter employee ID to search: ")
    person = employees.get(emp_id)
    if person is None:
        print("Employee not found.")
        return

    print(f"ID: {emp_id}")
    print(f"Name: {person['name']}")
    print(f"Age: {person['age']}")
    print(f"Department: {person['department']}")
    print(f"Salary: {person['salary']}")


def main_menu():
    """Show the menu until the user chooses Exit."""
    actions = {
        "1": add_employee,
        "2": view_employees,
        "3": search_employee,
    }
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "4":
            print("Thank you for using the Employee Management System.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid option. Choose 1, 2, 3, or 4.")
            continue
        action()


if __name__ == "__main__":
    main_menu()
