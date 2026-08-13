class Student:
    def __init__(self, name, age, grade, school, email):
        self.name = name
        self.age = age
        self.grade = grade
        self.school = school
        self.email = email

student1 = Student("John", 20, "10th Grade", "ABCD", "john@example.com")
student2 = Student("Jane", 22, "12th Grade", "EFGH", "jane@example.com")
print(student1.name)
print(student2.name)

def get_student_info(student):
    return f"Name: {student.name}, Age: {student.age}, Grade: {student.grade}, School: {student.school}, Email: {student.email}"

students = []
students.append(student1)
students.append(student2)

for student in students:
    print(get_student_info(student))