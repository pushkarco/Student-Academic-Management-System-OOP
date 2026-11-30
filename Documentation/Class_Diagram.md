# Class Diagram

The following class diagram represents the attributes, methods, inheritance and object composition used in the application.

```mermaid
classDiagram
    class Person {
        <<abstract>>
        -name: str
        +get_details()* str
    }
    class Student {
        -roll_number: str
        -department: str
        +subjects: dict
        +examination: Examination
        +attendance: Attendance
        +calculate_average() float
        +display_report() str
        +get_details() str
        +add_subject(subject) void
    }
    class Subject {
        -name: str
        -marks: float
    }
    class AcademicRecord {
        <<abstract>>
        +summary()* str
    }
    class Examination {
        -marks: dict
        +set_mark(subject, marks) void
        +calculate_average() float
        +calculate_grade() str
        +summary() str
    }
    class Attendance {
        -attended: int
        -total: int
        +record_sessions(attended, total) void
        +calculate_percentage() float
        +summary() str
    }
    class AcademicSystem {
        +students: dict
        +add_student()
        +search_student()
        +update_student()
        +delete_student()
        +enter_marks()
        +record_attendance()
        +generate_report()
    }
    Person <|-- Student
    AcademicRecord <|-- Examination
    AcademicRecord <|-- Attendance
    Student *-- Subject
    Student *-- Examination
    Student *-- Attendance
    AcademicSystem o-- Student
```

## Class Responsibilities
- **Person:** abstract parent class with a validated name.
- **Student:** student identity, department and associated academic objects; calculates average marks and prepares report text.
- **Subject:** a subject name and optional validated marks.
- **AcademicRecord:** abstract contract for academic summaries.
- **Examination:** examination marks, average and grade.
- **Attendance:** attendance session counts and percentage.
- **AcademicSystem:** student management and coordination of marks, attendance, reports and storage.
