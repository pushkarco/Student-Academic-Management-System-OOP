# Testing Report

Run from the repository root:
```bash
python -m unittest discover -s Tests -v
```

The automated test suite contains 19 tests.

| Testing area | Coverage |
|---|---|
| Functional | Student creation, search, update, delete, marks, grades, attendance and report |
| OOP | Abstract base classes, inheritance, encapsulation and polymorphic summaries |
| Exception | Invalid marks, invalid attendance, duplicates and missing records |
| Boundary | 0 and 100 marks; attended sessions cannot exceed total |
| File | CSV creation, save and reload; text report creation |
| Integration | Reload student with associated subjects, marks and attendance |

Also perform user testing by running the menu, checking displayed output and retrying after invalid input. Record debugging actions and retest after corrections.

## Test Cases
1. Instantiate concrete Student, Subject, Examination and Attendance objects.
2. Confirm abstract base classes cannot be instantiated directly.
3. Validate student identifiers, names and department.
4. Validate mark boundaries 0 and 100 and reject values outside the range.
5. Calculate examination average and grade.
6. Validate attendance counts and calculate attendance percentage.
7. Verify student add, search, update and delete.
8. Save student, subject, marks and attendance data to CSV and reload it.
9. Generate an academic report and verify its text file is saved.
