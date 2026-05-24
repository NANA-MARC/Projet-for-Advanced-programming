# =========================================
# STUDENT MANAGEMENT SYSTEM
# Advanced Programming Assignment
# Burkina Institute of Technology
# =========================================
# =========================================
# PARENT CLASS
# =========================================

class Person:

    # Constructor of the parent class
    def __init__(self, name, age, gender):

        # Attributes of the person
        self.name = name
        self.age = age
        self.gender = gender
        # =========================================

# CHILD CLASS
# =========================================

class Student(Person):

    # Constructor of the child class
    def __init__(self, name, age, gender,
                 student_id, course,
                 note1, note2, note3,
                 fees, is_member):

        # Call parent constructor
        super().__init__(name, age, gender)

        # Student attributes
        self.student_id = student_id
        self.course = course
        self.note1 = note1
        self.note2 = note2
        self.note3 = note3
        self.fees = fees
        self.is_member = is_member

    # Calculate student average
    def calculate_average(self):
        return (self.note1 + self.note2 + self.note3) / 3


    # Calculate discount
    def calculate_discount(self):

        # Club members get 10% discount
        if self.is_member:
            return self.fees * 0.10

        return 0


    # Calculate final school fees
    def final_fees(self):
        return self.fees - self.calculate_discount()
        # Magic method
    def __str__(self):

        return (
            f"\n===== STUDENT SUMMARY =====\n"
            f"Name: {self.name}\n"
            f"Age: {self.age}\n"
            f"Gender: {self.gender}\n"
            f"Student ID: {self.student_id}\n"
            f"Course: {self.course}\n"
            f"Average: {self.calculate_average():.2f}\n"
            f"School Fees: {self.fees}\n"
            f"Discount: {self.calculate_discount():.2f}\n"
            f"Final Fees: {self.final_fees():.2f}\n"
            f"Club Member: {self.is_member}\n"
        )
        # Static method decorator
    @staticmethod
    def school_name():
        return "Burkina Institute of Technology"
# =========================================
# USER INPUTS
# =========================================

# Input student name
name = input("Enter student name: ")

# Input gender
gender = input("Enter gender: ")
# Validate age input
while True:

    try:
        age = int(input("Enter age: "))
        break

    except ValueError:
        print("Invalid input. Please enter a number.")
# Input student ID
student_id = input("Enter student ID: ")

# Input course
course = input("Enter course name: ")
# Validate note 1
while True:

    try:
        note1 = float(input("Enter note 1: "))
        break

    except ValueError:
        print("Invalid input.")


# Validate note 2
while True:

    try:
        note2 = float(input("Enter note 2: "))
        break

    except ValueError:
        print("Invalid input.")


# Validate note 3
while True:

    try:
        note3 = float(input("Enter note 3: "))
        break

    except ValueError:
        print("Invalid input.")
# Validate school fees
while True:

    try:
        fees = float(input("Enter school fees: "))
        break

    except ValueError:
        print("Invalid input.")


# Boolean input
is_member = input(
    "Is the student a club member? (yes/no): "
).lower() == "yes"

# =========================================
# CREATE STUDENT OBJECT
# =========================================

student1 = Student(
    name,
    age,
    gender,
    student_id,
    course,
    note1,
    note2,
    note3,
    fees,
    is_member
)
# =========================================
# FINAL OUTPUT
# =========================================

print("\nSchool:", Student.school_name())

print(student1)