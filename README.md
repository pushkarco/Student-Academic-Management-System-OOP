# Student Academic Management System – Object-Oriented Software Development

A modular, menu-driven Python application implementing classes, objects, constructors, encapsulation, inheritance, abstraction and polymorphism. Student records, subjects, examination marks and attendance are stored in CSV files. Generated academic reports are saved as text files.

## Project Structure
```text
├── Source_Code/
│   ├── main.py
│   ├── models.py
│   ├── academic_system.py
│   └── storage.py
├── Student_Data/
│   ├── students.csv
│   ├── subjects.csv
│   ├── examinations.csv
│   └── attendance.csv
├── Reports/
├── Documentation/
├── Tests/
│   └── test_academic_system.py
└── README.md
```

## Requirements
- Python 3.10 or later
- No third-party packages required

## Run
From the repository root:
```bash
python Source_Code/main.py
```

## Test
```bash
python -m unittest discover -s Tests -v
```

## OOP Concepts
- **Inheritance:** Student extends the abstract Person class.
- **Encapsulation:** student, subject, examination and attendance data use private attributes and properties.
- **Abstraction:** Person and AcademicRecord define abstract interfaces.
- **Polymorphism:** Examination and Attendance implement their own summary() methods.
- **Constructors and objects:** each model initializes its own state.

## File Handling
CSV files in Student_Data persist student information, subject names, examination marks and attendance. Academic reports are written as text files in Reports.

## Grade Scale
A+ (90–100), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99), F (below 50). This scale is an implementation assumption because the assignment does not specify official thresholds.
