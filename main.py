# Placement Cell Student Profile Tracker
# Campus Automation Project

students = []

# Function to add student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    cgpa = float(input("Enter CGPA: "))
    backlogs = int(input("Enter Number of Backlogs: "))

    student = {
        "roll": roll,
        "name": name,
        "branch": branch,
        "cgpa": cgpa,
        "backlogs": backlogs
    }

    students.append(student)
    print("Student added successfully!\n")


# Function to display all students
def display_students():
    if len(students) == 0:
        print("No student records found.\n")
    else:
        print("\n--- Student Records ---")
        for s in students:
            print(f"Roll No: {s['roll']}")
            print(f"Name: {s['name']}")
            print(f"Branch: {s['branch']}")
            print(f"CGPA: {s['cgpa']}")
            print(f"Backlogs: {s['backlogs']}")
            print("-----------------------")


# Function to filter by branch
def filter_branch():
    branch = input("Enter Branch to Filter: ")

    found = False
    for s in students:
        if s["branch"].lower() == branch.lower():
            found = True
            print(f"\nRoll No: {s['roll']}")
            print(f"Name: {s['name']}")
            print(f"CGPA: {s['cgpa']}")
            print(f"Backlogs: {s['backlogs']}")
            print("-----------------------")

    if not found:
        print("No students found in this branch.\n")


# Function to update student details
def update_student():
    roll = input("Enter Roll Number to Update: ")

    for s in students:
        if s["roll"] == roll:
            s["cgpa"] = float(input("Enter New CGPA: "))
            s["backlogs"] = int(input("Enter New Backlogs Count: "))

            print("Student details updated successfully!\n")
            return

    print("Student not found.\n")


# Function to delete student
def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student removed successfully!\n")
            return

    print("Student not found.\n")


# Placement Eligibility Filter
def eligibility_filter():
    min_cgpa = float(input("Enter Minimum CGPA Required: "))
    max_backlogs = int(input("Enter Maximum Allowed Backlogs: "))

    eligible_students = []

    for s in students:
        if s["cgpa"] >= min_cgpa and s["backlogs"] <= max_backlogs:
            eligible_students.append(s)

    if len(eligible_students) == 0:
        print("No eligible students found.\n")
    else:
        print("\n--- Eligible Students ---")
        for s in eligible_students:
            print(f"Roll No: {s['roll']}")
            print(f"Name: {s['name']}")
            print(f"Branch: {s['branch']}")
            print(f"CGPA: {s['cgpa']}")
            print(f"Backlogs: {s['backlogs']}")
            print("-----------------------")


# Main Menu
while True:
    print("\n===== Placement Cell Student Tracker =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Filter Students by Branch")
    print("4. Update Student Details")
    print("5. Delete Student")
    print("6. Placement Eligibility Filter")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        filter_branch()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        eligibility_filter()

    elif choice == "7":
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Please try again.")