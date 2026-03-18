import json

def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    student = {"name": name, "age": age, "course": course}

    try:
        with open("students.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(student)

    with open("students.json", "w") as f:
        json.dump(data, f)

    print("Student added successfully!")

def view_students():
    try:
        with open("students.json", "r") as f:
            data = json.load(f)
            for i, student in enumerate(data):
                print(i, student)
    except:
        print("No data found")

def delete_student():
    view_students()
    index = int(input("Enter index to delete: "))

    with open("students.json", "r") as f:
        data = json.load(f)

    data.pop(index)

    with open("students.json", "w") as f:
        json.dump(data, f)

    print("Deleted successfully!")

def update_student():
    view_students()
    index = int(input("Enter index to update: "))

    with open("students.json", "r") as f:
        data = json.load(f)

    name = input("Enter new name: ")
    age = input("Enter new age: ")
    course = input("Enter new course: ")

    data[index] = {"name": name, "age": age, "course": course}

    with open("students.json", "w") as f:
        json.dump(data, f)

    print("Updated successfully!")

def search_student():
    name = input("Enter name to search: ")

    try:
        with open("students.json", "r") as f:
            data = json.load(f)

            found = False
            for student in data:
                if student["name"].lower() == name.lower():
                    print(student)
                    found = True

            if not found:
                print("Student not found")

    except:
        print("No data found")

while True:
    print("\n1.Add 2.View 3.Delete 4.Update 5.Search 6.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        update_student()
    elif choice=="5":
        search_student()
    elif choice=="6":
        break
    else:
        print("Invalid choice")