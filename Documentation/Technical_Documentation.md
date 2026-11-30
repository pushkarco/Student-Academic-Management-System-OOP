# Technical Documentation

## Architecture
- `models.py`: OOP entities, abstract classes, validation and calculations.
- `storage.py`: CSV file creation, reading and writing.
- `academic_system.py`: application operations and coordination.
- `main.py`: terminal menu and user interaction.

## OOP Concepts
- Classes and objects: Student, Subject, Attendance, Examination and AcademicSystem.
- Constructors: `__init__` initialises object state.
- Encapsulation: private attributes such as `__roll_number`, `__marks`, `__attended` and `__total`, exposed through properties or methods.
- Inheritance: Student extends Person.
- Abstraction: Person and AcademicRecord are abstract base classes.
- Polymorphism: Examination and Attendance implement their own `summary()` methods.

## CSV File Storage
Student_Data contains students.csv, subjects.csv, examinations.csv and attendance.csv. Files are created automatically when the application starts.

## Run
```bash
python Source_Code/main.py
```

## Test
```bash
python -m unittest discover -s Tests -v
```
