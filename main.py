import json
import os

class Student:
    def __init__(self, id, name, age):
        self.id = id
        self.name = name
        self.age = age

class StudentManager:
    def __init__(self):
        self.filename = "students.json"
        self.students = []
        self.load_from_file()

    def load_from_file(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for s in data:
                    self.students.append(Student(s['id'], s['name'], s['age']))

    def save_to_file(self):
        data = [{"id": s.id, "name": s.name, "age": s.age} for s in self.students]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Сохранено!")

    def add_student(self):
        idx = int(input("ID: "))
        name = input("Имя: ")
        age = int(input("Возраст: "))
        self.students.append(Student(idx, name, age))

    def show_students(self):
        for s in self.students:
            print(f"{s.id}. {s.name} ({s.age} лет)")

def main():
    manager = StudentManager()
    while True:
        print("\n1.Список 2.Добавить 3.Сохранить 0.Выход")
        choice = input("-> ")
        if choice == "1": manager.show_students()
        elif choice == "2": manager.add_student()
        elif choice == "3": manager.save_to_file()
        elif choice == "0":
            manager.save_to_file()
            break

if __name__ == "__main__":
    main()