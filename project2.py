from abc import ABC, abstractmethod

# ----------------------------
# List & Tuple
# ----------------------------
students = []

college = ("ABC College", "Karachi")


# ----------------------------
# Decorator
# ----------------------------
def welcome_decorator(func):
    def wrapper(*args, **kwargs):
        print("\n========== Student Management System ==========")
        return func(*args, **kwargs)
    return wrapper


# ----------------------------
# Parent Class
# ----------------------------
class Person:

    def __init__(self, name, age):
        self.name = name
        self._age = age      # Encapsulation


# ----------------------------
# Child Class
# ----------------------------
class Student(Person):

    def __init__(self, name, age, marks):
        super().__init__(name, age)      # super() keyword
        self.marks = marks

    def show(self):
        print(f"Name : {self.name}")
        print(f"Age  : {self._age}")
        print(f"Marks: {self.marks}")


# ----------------------------
# Abstraction
# ----------------------------
class Result(ABC):

    @abstractmethod
    def grade(self):
        pass


# ----------------------------
# Inheritance + Polymorphism
# ----------------------------
class GradeStudent(Student, Result):

    def grade(self):

        if self.marks >= 80:
            return "A"

        elif self.marks >= 60:
            return "B"

        elif self.marks >= 40:
            return "C"

        else:
            return "Fail"
          # ----------------------------
# Functions
# ----------------------------

@welcome_decorator
def add_student():

    name = input("Enter Name : ")
    age = int(input("Enter Age : "))
    marks = int(input("Enter Marks : "))

    student = GradeStudent(name, age, marks)

    students.append(student)

    print("\nStudent Added Successfully!")


@welcome_decorator
def show_students():

    if len(students) == 0:
        print("No Student Found!")
        return

    print("\nCollege:", college)

    for student in students:      # For Loop

        # Dictionary
        data = {
            "Name": student.name,
            "Age": student._age,
            "Marks": student.marks,
            "Grade": student.grade()
        }

        print("-------------------------")

        for key, value in data.items():
            print(f"{key} : {value}")

        print("-------------------------")
