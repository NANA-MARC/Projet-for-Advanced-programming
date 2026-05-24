# Student Management System

A simple student management project developed in Python for the Burkina Institute of Technology.

## Description

This program collects student information and calculates the student's grade average, discount amount, and final fees.

## Features

- Defines `Person` and `Student` classes
- Automatically computes the average of three grades
- Applies a 10% discount for club members
- Displays a student summary with final fees
- Interactive console input with numeric validation

## Main file

- `student_management.py` : main script for the project

## Requirements

- Python 3.x

## Run

Open a terminal in the project folder and run:

```bash
python3 student_management.py
```

Follow the prompts to enter:

- student name
- gender
- age
- student ID
- course name
- grade 1, grade 2, grade 3
- school fees
- club member status (`yes` or `no`)

## Output

The program prints:

- school name
- the student's full summary
- average grade
- discount amount
- final fees to pay

## Code structure

- `Person`: base class containing `name`, `age`, `gender`
- `Student`: derived class with `student_id`, `course`, `note1`, `note2`, `note3`, `fees`, `is_member`
- methods `calculate_average()`, `calculate_discount()`, `final_fees()`, and `school_name()`

## Notes

This project is intended as an educational example and can be enhanced by adding:

- student storage in a file or database
- graphical user interface
- support for multiple students
- additional data validation
