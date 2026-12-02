# Student Savings Group Management System

A Python 3 console-based OOP project for managing student savings groups.

## Features
- Register students
- Create savings groups
- Automatically assign the group creator as administrator
- Join groups with duplicate and capacity checks
- Record contributions using cash, mobile money or bank transfer payment types
- View groups, members and contributions
- Validate input and protect important attributes

## OOP concepts
- Encapsulation: private attributes and public properties
- Abstraction: abstract PaymentMethod interface
- Inheritance: Student and Administrator inherit from User; payment types inherit from PaymentMethod
- Polymorphism: each payment class implements process()

## Setup
Open a terminal in this folder and run:

```bash
python --version
python main.py
```

On some Windows installations, use `py main.py`.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Important limitation
This version stores application data in memory while the program is running.
Records are cleared when the program exits. The SQLite connection helper is provided
as a starting point for adding permanent database storage. Payment processing is a
classroom simulation; it does not connect to real mobile money or bank services.
