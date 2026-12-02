students = {}


def add_student():
    print("\n--- Add New Student ---")
    roll_no = input("Enter Roll Number : ").strip()
    if roll_no in students:
        print("Student with this Roll Number already exists!")
        return

    name = input("Enter Student Name: ").strip()
    dept = input("Enter Department  : ").strip()
    try:
        marks = float(input("Enter Marks (%)   : ").strip())
    except ValueError:
        print("Invalid marks! Please enter a numeric value.")
        return

    students[roll_no] = {"name": name, "dept": dept, "marks": marks}
    print("Student added successfully!")


def view_students():
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return

    print(f"{'Roll No':<8}| {'Name':<14}| {'Department':<11}| Marks")
    print("-" * 45)
    for roll_no, info in students.items():
        print(
            f"{roll_no:<8}| {info['name']:<14}| {info['dept']:<11}| {info['marks']}%"
        )


def search_student():
    print("\n--- Search Student ---")
    roll_no = input("Enter Roll Number to search: ").strip()
    if roll_no in students:
        info = students[roll_no]
        print("Record Found:")
        print(f"  Roll No    : {roll_no}")
        print(f"  Name       : {info['name']}")
        print(f"  Department : {info['dept']}")
        print(f"  Marks      : {info['marks']}%")
    else:
        print("Student record not found.")


def update_student():
    print("\n--- Update Student Details ---")
    roll_no = input("Enter Roll Number to update: ").strip()
    if roll_no not in students:
        print("Student record not found.")
        return

    info = students[roll_no]
    new_name = input(
        f"Enter New Name (leave blank to keep '{info['name']}'): "
    ).strip()
    new_dept = input(
        f"Enter New Department (leave blank to keep '{info['dept']}'): "
    ).strip()
    new_marks = input("Enter New Marks (leave blank to keep current): ").strip()

    if new_name:
        info["name"] = new_name
    if new_dept:
        info["dept"] = new_dept
    if new_marks:
        try:
            info["marks"] = float(new_marks)
        except ValueError:
            print("Invalid marks entered; keeping previous marks.")

    print("Student record updated successfully!")


def delete_student():
    print("\n--- Delete Student ---")
    roll_no = input("Enter Roll Number to delete: ").strip()
    if roll_no not in students:
        print("Student record not found.")
        return

    confirm = (
        input(
            f"Are you sure you want to delete {students[roll_no]['name']}? (y/n): "
        )
        .strip()
        .lower()
    )
    if confirm in ("y", "yes"):
        del students[roll_no]
        print("Student record deleted successfully!")
    else:
        print("Deletion cancelled.")


def main():
    while True:
        print("\n========================================")
        print("       STUDENT MANAGEMENT SYSTEM        ")
        print("========================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll No")
        print("4. Update Student Details")
        print("5. Delete Student")
        print("6. Exit")
        print("-" * 40)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
