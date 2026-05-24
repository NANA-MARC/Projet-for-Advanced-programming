# Student Management System

A robust, object-oriented Student Management System developed in Python for **PRG1406 — Advanced Programming (Python and C)** at the **Burkina Institute of Technology**.

---

## 📖 Description

This interactive console-based application collects, validates, and processes student records. It automatically calculates grade averages, financial discount eligibility (based on club membership), and outputs a clean, well-formatted student registration summary.

It serves as a comprehensive educational demonstration of core Object-Oriented Programming (OOP) concepts in Python.

---

## 🚀 Key Features

- **Object-Oriented Architecture:** Implements a clear class hierarchy with inheritance (`Person` → `Student`).
- **Magic Methods:** Leverages `__str__` overrides for customized string representations.
- **Decorators:** Utilizes the `@staticmethod` decorator for class-level helper functions.
- **Robust Input Validation:** Prevents program crashes by implementing resilient loop-based exception handling (`try-except`) for all float, integer, and non-empty string prompt inputs.
- **Financial Calculations:** Automatically computes a 10% student fee discount for active club members.
- **Academic Mentions:** Evaluates student average scores and assigns standard Bit-compatible mentions (e.g., *Excellent*, *Very Good*, *Good*, *Pass*, or *Insufficient*).

---

## 🛠️ Requirements & Run Guide

### Requirements
- **Python 3.x** or higher.

### Run the Application
Open your terminal in the project directory and execute:

```bash
python3 student_management.py
```

---

## 📥 Interactive Inputs

Upon execution, the terminal will prompt you to enter:
1. **Full Name** *(String - cannot be empty)*
2. **Gender (M/F/Other)** *(String - cannot be empty)*
3. **Age** *(Integer - validated between 5 and 100)*
4. **Student ID** *(String - cannot be empty)*
5. **Course Name** *(String - cannot be empty)*
6. **Grades 1, 2, and 3** *(Floats - validated between 0.0 and 20.0)*
7. **School Fees** *(Float - validated non-negative)*
8. **Club Member Status** *(Boolean - matches `yes` / `no`)*

---

## 💻 Example Console Execution & Output

Below is an example of what the English execution look and feel like:

```text
==================================================
  Welcome — Burkina Institute of Technology
  Student Management System
==================================================

  Please fill in the following information:

  Full Name          : Nana Marc
  Gender (M/F/Other) : M
  Age                : 21
  Student ID         : BIT-2026-0943
  Course Name        : Advanced Python Programming

  Enter the three grades (between 0 and 20):
  Grade 1            : 16.5
  Grade 2            : 15.0
  Grade 3            : 17.0

  School Fees        : 250000
  Club Member?        (yes / no) : yes

==================================================
  STUDENT SUMMARY
  Burkina Institute of Technology
==================================================
  Full Name       : Nana Marc
  Gender          : M
  Age             : 21 years old
  Student ID      : BIT-2026-0943
  Course          : Advanced Python Programming
--------------------------------------------------
  Grade 1         : 16.5 / 20
  Grade 2         : 15.0 / 20
  Grade 3         : 17.0 / 20
  Average         : 16.17 / 20  →  Excellent
--------------------------------------------------
  Base Fees       : 250,000 FCFA
  Club Member     : Yes ✓
  Discount (10%)  : 25,000 FCFA
  Final Fees      : 225,000 FCFA
==================================================

  ✅  Record for Nana Marc saved successfully.
  School: Burkina Institute of Technology
```

---

## 🏗️ Code Architecture

The codebase is organized as follows:

```mermaid
classDiagram
    class Person {
        +str name
        +int age
        +str gender
        +__str__() str
    }
    class Student {
        +str school
        +str student_id
        +str course
        +float note1
        +float note2
        +float note3
        +float fees
        +bool is_member
        +calculate_average() float
        +calculate_discount() float
        +final_fees() float
        +school_name() str$
        +__str__() str
    }
    Person <|-- Student : Inherits
```

### 1. `Person` (Base Class)
- Represents core personal attributes: `name` (str), `age` (int), and `gender` (str).
- Implements basic `__str__` for logging.

### 2. `Student` (Child Class)
- Inherits from `Person`.
- Extends the model with academic and financial fields: `student_id`, `course`, `note1`, `note2`, `note3`, `fees`, and `is_member`.
- Includes:
  - **`calculate_average()`**: Computes the mean of the three grades.
  - **`calculate_discount()`**: Calculates a 10% discount on base fees if `is_member` is `True`.
  - **`final_fees()`**: Computes the net school fees.
  - **`school_name()`**: A `@staticmethod` returning the BIT institution name.
  - **`__str__()`**: Overrides the string method to generate the beautiful ASCII output summary table shown above.

### 3. Input Validation Utility Helpers
- **`get_int(prompt, min, max)`**: Validates integer input within bounds.
- **`get_float(prompt, min, max)`**: Validates decimal values within bounds.
- **`get_nonempty_string(prompt)`**: Restricts prompts from accepting whitespace or empty submissions.

---

## 📝 Educational Future Roadmap

To enhance this project, future students can implement:
1. **Persistent Storage:** Storing records in a local SQLite database or JSON file.
2. **Graphical User Interface (GUI):** A PyQt or Tkinter interface to replace the terminal prompts.
3. **Multi-Student Operations:** Support for batch entry, sorting by grade average, and class stat reports.
