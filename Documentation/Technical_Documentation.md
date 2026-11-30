# Technical Documentation

## Architecture
- `models.py`: OOP entities, abstract classes, validation and calculations.
- `storage.py`: CSV file creation, reading and writing.
- `academic_system.py`: application operations and coordination.
- `main.py`: terminal menu and user interaction.

## OOP Concepts
- **Classes and objects:** Student, Subject, Attendance, Examination and AcademicSystem.
- **Constructors:** `__init__` initialises object state.
- **Encapsulation:** private attributes such as `__roll_number`, `__marks`, `__attended` and `__total`, exposed through properties or methods.
- **Inheritance:** Student extends Person.
- **Abstraction:** Person and AcademicRecord are abstract base classes.
- **Polymorphism:** Examination and Attendance implement their own `summary()` methods.
- **Object methods:** Student provides `calculate_average()` and `display_report()`.

## File Handling
The `Student_Data` directory contains:
- `students.csv`: roll number, name and department.
- `subjects.csv`: subjects associated with each student.
- `examinations.csv`: subject marks for each student.
- `attendance.csv`: sessions attended and total sessions.

CSV files persist student records, subjects, marks and attendance. The `Reports` directory stores generated academic reports as text files named `report_<roll_number>.txt`.

## Run
```bash
python Source_Code/main.py
```

## Test
```bash
python -m unittest discover -s Tests -v
```
