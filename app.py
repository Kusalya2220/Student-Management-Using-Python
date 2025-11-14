
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "students.json"

def load_students():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)

def generate_id(students):
    if not students:
        return 1
    return max(s['id'] for s in students) + 1

def add_student():
    students = load_students()
    name = input("Name: ").strip()
    age = input("Age: ").strip()
    course = input("Course: ").strip()
    student = {
        "id": generate_id(students),
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)
    save_students(students)
    print(f"Added student with ID {student['id']}")

def view_students():
    students = load_students()
    if not students:
        print("No students found.")
        return
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Course: {s['course']}")

def find_student_by_id(sid):
    students = load_students()
    for s in students:
        if s['id'] == sid:
            return s
    return None

def search_student():
    try:
        sid = int(input("Enter student ID to search: "))
    except ValueError:
        print("Invalid ID.")
        return
    s = find_student_by_id(sid)
    if s:
        print(f"Found: ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Course: {s['course']}")
    else:
        print("Student not found.")

def update_student():
    try:
        sid = int(input("Enter student ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return
    students = load_students()
    for i, s in enumerate(students):
        if s['id'] == sid:
            print("Leave blank to keep current value.")
            name = input(f"Name [{s['name']}]: ").strip() or s['name']
            age = input(f"Age [{s['age']}]: ").strip() or s['age']
            course = input(f"Course [{s['course']}]: ").strip() or s['course']
            students[i] = {"id": sid, "name": name, "age": age, "course": course}
            save_students(students)
            print("Student updated.")
            return
    print("Student not found.")

def delete_student():
    try:
        sid = int(input("Enter student ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    students = load_students()
    new = [s for s in students if s['id'] != sid]
    if len(new) == len(students):
        print("Student not found.")
        return
    save_students(new)
    print("Student deleted.")

def export_csv():
    import csv
    students = load_students()
    if not students:
        print("No students to export.")
        return
    out = Path(__file__).parent / "students_export.csv"
    with open(out, "w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["id","name","age","course"])
        for s in students:
            writer.writerow([s['id'], s['name'], s['age'], s['course']])
    print(f"Exported to {out}")

def menu():
    actions = {
        '1': ('Add student', add_student),
        '2': ('View all students', view_students),
        '3': ('Search student by ID', search_student),
        '4': ('Update student', update_student),
        '5': ('Delete student', delete_student),
        '6': ('Export to CSV', export_csv),
        '0': ('Exit', None)
    }
    while True:
        print('\nStudent Management System')
        for k, v in actions.items():
            print(f"{k}. {v[0]}")
        choice = input('Choose: ').strip()
        if choice == '0':
            print('Goodbye!')
            break
        action = actions.get(choice)
        if action:
            action[1]()
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    menu()
