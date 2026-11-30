# Flowcharts

## Add Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll, name and department/]
 B --> C{Fields valid and roll unique?}
 C -- No --> D[Display error] --> B
 C -- Yes --> E[Create Student object] --> F[Store in AcademicSystem] --> G[Save CSV] --> H([Stop])
```

## Search Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/] --> C{Student exists?}
 C -- Yes --> D[Display details] --> E([Stop])
 C -- No --> F[Handle missing record] --> E
```

## Calculate Grades
```mermaid
flowchart TD
 A([Start]) --> B[Read subject marks] --> C{Marks available?}
 C -- No --> D[Average is zero] --> F[Compare grade thresholds]
 C -- Yes --> E[Calculate sum / count] --> F
 F --> G[Return grade] --> H([Stop])
```

## Attendance Tracking
```mermaid
flowchart TD
 A([Start]) --> B[/Enter attended and total sessions/] --> C{Counts valid and attended <= total?}
 C -- No --> D[Show validation error] --> B
 C -- Yes --> E[Store counts] --> F[Calculate percentage] --> G[Save CSV] --> H([Stop])
```
