from grade_manager import GradeManager


manager = GradeManager()

while True:

    print("\n===== Student Grade Manager =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Calculate Average")
    print("4. Highest Mark")
    print("5. Lowest Mark")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Student Name: ")
        mark = float(input("Student Mark: "))
        manager.add_student(name, mark)

    elif choice == "2":
        for student in manager.get_students():
            print(student)

    elif choice == "3":
        print("Average:", manager.get_average())

    elif choice == "4":
        student = manager.get_highest_mark()

        if student:
            print("Highest:", student)

    elif choice == "5":
        student = manager.get_lowest_mark()

        if student:
            print("Lowest:", student)

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid option")