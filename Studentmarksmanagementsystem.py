students = {}

while True:
    print()
    print("\n  STUDENT MARKS MANAGEMENT SYSTEM")
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")

    choice = input("\n Enter your Choice (1-5): ").strip()

    # Add Students
    if choice == "1":

        id = input("Enter Student Id   : ").strip()

        if id in students:
            print("\n   Student Exsist")

        else:
            name = input("Enter Student Name : ")
            marks = float(input("Enter Student Marks: "))

            if marks >= 90 and marks < 80:
                grade = "A"
            elif marks >= 80:
                grade = "B"
            elif marks >= 70:
                grade = "C"
            elif marks >= 60:
                grade = "D"
            else :
                grade = "F"

            students[id] = {
                "name" : name,
                "marks" : marks,
                "grade" : grade
            }

            print("\n   Student Added")

    elif choice == "2":

        if len(students) == 0:
            print("\nStudent Not Found")

        else:
            print("\n  Student Records")

            for id, details  in students.items():
                print(f"\nId  : {id}")
                print(f"Name  : {details['name']}")
                print(f"Marks : {details['marks']}")
                print(f"Grade : {details['grade']}")
                print("--------------------")

    elif choice == "3":
        if len(students) == 0:
            print("\n   Student Not Found")

        else:
            search = input("Enter Student Id: ").strip()

            if search in students:
                print(f"\nId  : {search}")
                print(f"Name  : {students[search]['name']}")
                print(f"Marks : {students[search]['marks']}")
                print(f"Grade : {students[search]['grade']}")
                print("--------------------")

            else:
                print("\n   Student Not Found")

    elif choice == "4":
        if len(students) == 0:
            print("\n   Student Not Found")

        else:
            update = input("Enter Student Id: ").strip()

            if update in students:
                new_marks = float(input("Enter Student New Marks: "))

                if new_marks >= 90:
                    grade = "A"
                elif new_marks >= 80:
                    grade = "B"
                elif new_marks >= 70:
                    grade = "C"
                elif new_marks >= 60:
                    grade = "D"
                else:
                    grade = "F"

                students[update]['marks'] = new_marks
                students[update]['grade'] = grade

                print("\n   Student Marks Entered Successful")

    elif choice == "5":

        if len(students) == 0:
            print("\n   Student Not Found")

        else:
            delete = input("Enter Student Id: ").strip()

            if delete in students:
                del students[delete]
                print("\n   Student Deleted")

            else:
                print("\n   Student Not Found")

    else:
        print("\nInvalid Enter Choice from 1 to 5")