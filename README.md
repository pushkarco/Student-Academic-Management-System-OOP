# Student Academic Management System – Object-Oriented Software Development

A modular, menu-driven Python application implementing classes, objects, inheritance, encapsulation, abstraction and polymorphism. Student records, marks and attendance are stored in CSV files.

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
├── Documentation/
├── Tests/
└── Screenshots/
```

## Requirements
Python 3; no third-party packages.

## Run
```bash
python Source_Code/main.py
```

## Test
```bash
python -m unittest discover -s Tests -v
```

Grade thresholds are an implementation assumption because the assignment does not specify a grade scale. Current default: A+ (90+), A (80+), B (70+), C (60+), D (50+), F (below 50).
