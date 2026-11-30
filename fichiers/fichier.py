f = open("students.txt", "a+")

while True:
    print(
        "\n===== STUDENT MANAGEMENT =====\n"
        "1. Create student\n"
        "2. Display all students\n"
        "3. Search student\n"
        "4. Update student\n"
        "5. Delete student\n"
        "0. Exit\n"
    )

    choice = int(input("Choose a number: "))

    match choice:
        case 1:
            identifiant = input("Enter student number: ")
            name = input("Enter student last name: ")
            firstname = input("Enter student first name: ")
            age = int(input("Enter student age: "))
            grade = input("Enter student grade: ")

            f.seek(0, 2)
            f.write(f"{identifiant},{name},{firstname},{age},{grade}\n")
            f.flush()
            print("Student added successfully!")

        case 2:
            f.seek(0)
            lines = f.readlines()

            if not lines:
                print("No students found!")
            else:
                for line in lines:
                    print(line.strip().replace(",", " - "))

        case 3:
            value = input("Search student ID: ")
            f.seek(0)
            lines = f.readlines()
            found = False

            for line in lines:
                data = line.strip().split(",")

                if data[0] == value:
                    print("Student found:", line.strip())
                    found = True
                    break

            if not found:
                print("Student not found!")

        case 4:
            index = input("Enter student ID to update: ")
            f.seek(0)
            lines = f.readlines()
            found = False
            new_lines = []

            for line in lines:
                data = line.strip().split(",")

                if data[0] == index:
                    print("Student found:", line.strip())
                    name = input("Enter new last name: ")
                    firstname = input("Enter new first name: ")
                    age = input("Enter new age: ")
                    grade = input("Enter new grade: ")
                    line = f"{index},{name},{firstname},{age},{grade}\n"
                    found = True

                new_lines.append(line)

            if found:
                f.seek(0)
                f.truncate()
                f.writelines(new_lines)
                f.flush()
                print("Student updated successfully!")
            else:
                print("Student not found!")

        case 5:
            index = input("Enter student ID to delete: ")
            f.seek(0)
            lines = f.readlines()
            new_lines = []
            found = False

            for line in lines:
                data = line.strip().split(",")

                if data[0] == index:
                    found = True
                else:
                    new_lines.append(line)

            if found:
                f.seek(0)
                f.truncate()
                f.writelines(new_lines)
                f.flush()
                print("Student deleted successfully!")
            else:
                print("Student not found!")

        case 0:
            print("End programme!")
            break

        case _:
            print("Invalid choice!")

f.close()
