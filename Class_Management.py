class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

    def display(self):
        print(f"Student ID: {self.student_id}, Name: {self.name}")
class Teacher:
    def __init__(self, teacher_id, name, subject):
        self.teacher_id = teacher_id
        self.name = name
        self.subject = subject

    def display(self):
        print(f"Teacher ID: {self.teacher_id}, Name: {self.name}, Subject: {self.subject}")
class Course:
    def __init__(self, code, name, teacher, students):
        self.code = code
        self.name = name
        self.teacher = teacher
        self.students = students

    def display(self):
        print(f"\nCourse Code: {self.code}, Name: {self.name}")
        print("Teacher:")
        self.teacher.display()
        print("Students:")
        if self.students:
            for student in self.students:
                student.display()
        else:
            print("No students enrolled.")
def main():
    students, teachers, courses = [], [], []

    while True:
        print("\n1. Register Student\n2. Register Teacher\n3. Register Course\n4. Display All\n5. Exit")
        choice = int(input("Choose an option: "))

        if choice == 1:
            student_id, name = input("Enter student ID, Name (separated by space): ").split()
            students.append(Student(student_id, name))

        elif choice == 2:
            teacher_id, name, subject = input("Enter teacher ID, Name, Subject (separated by space): ").split()
            teachers.append(Teacher(teacher_id, name, subject))

        elif choice == 3:
            course_code, course_name = input("Enter course code and name (separated by space): ").split()
            teacher_name = input("Enter teacher name: ")
            teacher = next((t for t in teachers if t.name == teacher_name), None)
            if not teacher:
                print("Teacher not found!")
                continue
            course_students = [s for s in students if input(f"Add {s.name} to the course? (y/n): ").lower() == 'y']
            courses.append(Course(course_code, course_name, teacher, course_students))

        elif choice == 4:
            if courses:
                for course in courses:
                    course.display()
            else:
                print("No courses available.")

        elif choice == 5:
            break

if __name__ == "__main__":
    main()