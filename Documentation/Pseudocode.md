# Pseudocode

## Add Student
```
BEGIN
 INPUT roll number, name, department
 IF required field empty OR roll already exists
   DISPLAY validation error
 ELSE
   CREATE Student object
   ADD object to AcademicSystem
   SAVE student records to CSV
   DISPLAY success
 END IF
END
```

## Search Student
```
BEGIN
 INPUT roll number
 SEARCH AcademicSystem students
 IF found DISPLAY student details
 ELSE HANDLE missing student exception
END
```

## Calculate Grades
```
BEGIN
 GET examination marks
 IF no marks SET average to 0
 ELSE SET average to sum of marks / count
 IF average >= 90 SET grade A+
 ELSE IF average >= 80 SET grade A
 ELSE IF average >= 70 SET grade B
 ELSE IF average >= 60 SET grade C
 ELSE IF average >= 50 SET grade D
 ELSE SET grade F
 DISPLAY average and grade
END
```

## Attendance Tracking
```
BEGIN
 INPUT attended and total sessions
 IF negative counts OR attended > total DISPLAY error
 ELSE STORE counts
 IF total is zero SET percentage to 0
 ELSE SET percentage to attended / total * 100
 SAVE attendance to CSV
 DISPLAY percentage
END
```

## Update and Delete
UPDATE: Find student, validate new fields, update object and save CSV.
DELETE: Find student, remove from collection and rewrite CSV records.
