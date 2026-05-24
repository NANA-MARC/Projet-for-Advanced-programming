# =============================================================================
# PRG1406 — Advanced Programming (Python and C)
# Burkina Institute of Technology
# Group Assignment 1 — Student Management System
# =============================================================================

# =============================================================================
# PART 3 — Magic Methods : __str__ is defined in Student below
# PART 4 — Decorator     : @staticmethod is used in Student.school_name()
# =============================================================================


# -----------------------------------------------------------------------------
# PART 2 — PARENT CLASS : Person
# -----------------------------------------------------------------------------
class Person:
    """
    Base class representing a person.
    Contains: name (str), age (int), gender (str)
    """

    def __init__(self, name: str, age: int, gender: str):
        self.name: str = name      # str  — Part 1
        self.age: int = age        # int  — Part 1
        self.gender: str = gender  # str  — Part 1

    def __str__(self) -> str:
        """
        PART 3 — Magic method __str__
        Called automatically by print(object).
        """
        return f"Person(name={self.name}, age={self.age}, gender={self.gender})"


# -----------------------------------------------------------------------------
# PART 2 — CHILD CLASS : Student  (inherits from Person)
# -----------------------------------------------------------------------------
class Student(Person):
    """
    Student class — child of Person.
    Adds: student_id, course, grades, fees, is_member.
    Student IS A Person → the relationship makes sense.
    """

    school: str = "Burkina Institute of Technology"  # class attribute

    def __init__(
        self,
        name: str,
        age: int,
        gender: str,
        student_id: str,
        course: str,
        note1: float,
        note2: float,
        note3: float,
        fees: float,
        is_member: bool,
    ):
        # PART 2 — call parent constructor
        super().__init__(name, age, gender)

        # Additional attributes — PART 2 requires at least one
        self.student_id: str = student_id   # str  — Part 1
        self.course: str = course           # str  — Part 1
        self.note1: float = note1           # float — Part 1
        self.note2: float = note2           # float — Part 1
        self.note3: float = note3           # float — Part 1
        self.fees: float = fees             # float — Part 1
        self.is_member: bool = is_member    # bool  — Part 1 (correct: compare == "yes")

    # ------------------------------------------------------------------
    # PART 1 — Arithmetic expressions (3 minimum required)
    # ------------------------------------------------------------------

    def calculate_average(self) -> float:
        """Arithmetic expression 1: average of three grades."""
        return (self.note1 + self.note2 + self.note3) / 3

    def calculate_discount(self) -> float:
        """Arithmetic expression 2: 10% discount for members."""
        return self.fees * 0.10 if self.is_member else 0.0

    def final_fees(self) -> float:
        """Arithmetic expression 3: fees after discount."""
        return self.fees - self.calculate_discount()

    # ------------------------------------------------------------------
    # PART 4 — Decorator : @staticmethod
    # A @staticmethod receives neither self nor cls.
    # It is bound to the class, not an instance.
    # Used here because school_name() does not need any instance data.
    # ------------------------------------------------------------------

    @staticmethod
    def school_name() -> str:
        """Returns the school name. No access to self required."""
        return Student.school

    # ------------------------------------------------------------------
    # PART 3 — Magic method __str__ (override from Person)
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        """
        Controls what is displayed when doing print(student).
        Displays the student's complete summary.
        """
        avg = self.calculate_average()
        discount = self.calculate_discount()
        final = self.final_fees()
        member_status = "Yes ✓" if self.is_member else "No ✗"

        # Grade evaluation
        if avg >= 16:
            mention = "Excellent"
        elif avg >= 14:
            mention = "Very Good"
        elif avg >= 12:
            mention = "Good"
        elif avg >= 10:
            mention = "Pass"
        else:
            mention = "Insufficient"

        # f-strings for all display — Part 1
        separator = "=" * 50
        return (
            f"\n{separator}\n"
            f"  STUDENT SUMMARY\n"
            f"  {Student.school_name()}\n"
            f"{separator}\n"
            f"  Full Name       : {self.name}\n"
            f"  Gender          : {self.gender}\n"
            f"  Age             : {self.age} years old\n"
            f"  Student ID      : {self.student_id}\n"
            f"  Course          : {self.course}\n"
            f"{'-' * 50}\n"
            f"  Grade 1         : {self.note1:.1f} / 20\n"
            f"  Grade 2         : {self.note2:.1f} / 20\n"
            f"  Grade 3         : {self.note3:.1f} / 20\n"
            f"  Average         : {avg:.2f} / 20  →  {mention}\n"
            f"{'-' * 50}\n"
            f"  Base Fees       : {self.fees:,.0f} FCFA\n"
            f"  Club Member     : {member_status}\n"
            f"  Discount (10%)  : {discount:,.0f} FCFA\n"
            f"  Final Fees      : {final:,.0f} FCFA\n"
            f"{separator}"
        )


# =============================================================================
# PART 1 — Input validation helpers
# Validation: while loop + try/except, re-prompt on bad input
# =============================================================================

def get_int(prompt: str, min_val: int = 0, max_val: int = 150) -> int:
    """Prompts for an integer. Loops until a valid value is provided."""
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"  ⚠  Expected value between {min_val} and {max_val}. Try again.")
        except ValueError:
            print("  ⚠  Not a valid integer. Try again.")


def get_float(prompt: str, min_val: float = 0.0, max_val: float = float("inf")) -> float:
    """Prompts for a decimal number. Loops until a valid value is provided."""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"  ⚠  Expected value between {min_val} and {max_val}. Try again.")
        except ValueError:
            print("  ⚠  Not a valid number. Try again.")


def get_nonempty_string(prompt: str) -> str:
    """Prompts for a non-empty string. Loops if user just presses Enter."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ⚠  This field cannot be empty. Try again.")


# =============================================================================
# MAIN — Main Program
# 10+ input() calls, all four types used, f-strings throughout
# =============================================================================

def main():
    print(f"\n{'=' * 50}")
    print(f"  Welcome — {Student.school_name()}")   # @staticmethod called here
    print(f"  Student Management System")
    print(f"{'=' * 50}\n")

    print("  Please fill in the following information:\n")

    # ----- Personal Information ---------------------------------------------
    name = get_nonempty_string("  Full Name          : ")          # input 1 — str
    gender = get_nonempty_string("  Gender (M/F/Other) : ")        # input 2 — str
    age = get_int("  Age                : ", 5, 100)               # input 3 — int

    # ----- Academic Information ----------------------------------------------
    student_id = get_nonempty_string("  Student ID         : ")    # input 4 — str
    course = get_nonempty_string("  Course Name        : ")        # input 5 — str

    print("\n  Enter the three grades (between 0 and 20):")
    note1 = get_float("  Grade 1            : ", 0, 20)            # input 6 — float
    note2 = get_float("  Grade 2            : ", 0, 20)            # input 7 — float
    note3 = get_float("  Grade 3            : ", 0, 20)            # input 8 — float

    # ----- Financial Information ---------------------------------------------
    print()
    fees = get_float("  School Fees        : ", 0)                 # input 9 — float

    # ----- Club Membership — CORRECT boolean (Part 1) -----------------------
    # correct bool: compare the string, NOT bool(input(...))
    raw_member = input(
        "  Club Member?        (yes / no) : "                      # input 10 — str → bool
    ).strip().lower()
    is_member: bool = raw_member == "yes"                          # bool — Part 1

    # ----- Student Object Creation ------------------------------------------
    student = Student(
        name=name,
        age=age,
        gender=gender,
        student_id=student_id,
        course=course,
        note1=note1,
        note2=note2,
        note3=note3,
        fees=fees,
        is_member=is_member,
    )

    # ----- Displaying the Summary — __str__ called automatically -----------
    print(student)

    # ----- Confirmation message with f-string --------------------------------
    print(f"\n  ✅  Record for {student.name} saved successfully.")
    print(f"  School: {Student.school_name()}\n")


# =============================================================================
# Entry Point
# =============================================================================
if __name__ == "__main__":
    main()