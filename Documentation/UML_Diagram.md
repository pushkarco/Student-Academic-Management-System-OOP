# UML Diagram and Object Relationships

This UML overview shows how objects collaborate in the Student Academic Management System.

```mermaid
flowchart TD
    AS[AcademicSystem] -->|manages many| ST[Student]
    ST -->|contains| SUB[Subject]
    ST -->|owns| EX[Examination]
    ST -->|owns| AT[Attendance]
    P[Person abstract class] -.->|inheritance| ST
    AR[AcademicRecord abstract class] -.->|inheritance| EX
    AR -.->|inheritance| AT
    EX -->|calculates| GR[Average and Grade]
    AT -->|calculates| AP[Attendance Percentage]
    AS -->|persists through| CSV[CSVStorage]
    CSV --> SF[(students.csv)]
    CSV --> SJF[(subjects.csv)]
    CSV --> EF[(examinations.csv)]
    CSV --> AF[(attendance.csv)]
```

## Relationships
- **Inheritance:** Student derives from Person. Examination and Attendance derive from abstract AcademicRecord.
- **Composition:** a Student contains subject objects and has examination and attendance objects.
- **Aggregation:** AcademicSystem maintains a collection of student objects.
- **Polymorphism:** Examination and Attendance implement summary() with different output.
- **Persistence dependency:** AcademicSystem uses CSVStorage to save and load student, subject, examination and attendance data.
