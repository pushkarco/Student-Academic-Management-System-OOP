# UML Class Diagram

```mermaid
classDiagram
 class Person { <<abstract>> -name: str +get_details()* }
 class Student { -roll_number: str -department: str +get_details() +add_subject() }
 class Subject { -name: str -marks: float }
 class AcademicRecord { <<abstract>> +summary()* }
 class Examination { -marks: dict +set_mark() +calculate_average() +calculate_grade() +summary() }
 class Attendance { -attended: int -total: int +record_sessions() +calculate_percentage() +summary() }
 class AcademicSystem { +add_student() +search_student() +update_student() +delete_student() +enter_marks() +record_attendance() +generate_report() }
 Person <|-- Student
 AcademicRecord <|-- Examination
 AcademicRecord <|-- Attendance
 Student *-- Subject
 Student *-- Examination
 Student *-- Attendance
 AcademicSystem o-- Student
```

## Relationships
- Inheritance: Student extends Person.
- Abstraction: Person and AcademicRecord are abstract base classes.
- Polymorphism: Examination and Attendance each implement summary().
- Composition: Student owns subject, examination and attendance objects.
- Aggregation: AcademicSystem manages multiple Student objects.
