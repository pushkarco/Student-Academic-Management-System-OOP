# Testing Report

**Automated test result:** 19 tests passed, 0 failures and 0 errors when the project test suite was run with Python 3.13 using:

```bash
python -m unittest discover -s Tests -v
```

A command-line smoke test also completed student creation, subject marks entry, attendance recording, report generation, text report saving and normal exit. The smoke test used temporary project data.

| Testing area | Coverage |
|---|---|
| Functional | Student creation, search, update, delete, marks, grades, attendance and report |
| OOP | Abstract base classes, inheritance, encapsulation and polymorphic summaries |
| Exception | Invalid marks, invalid attendance, duplicates and missing records |
| Boundary | 0 and 100 marks; attended sessions cannot exceed total |
| File | CSV creation, save and reload; text report creation |
| Integration | Reload student with associated subjects, marks and attendance |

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

## User Testing and Debugging
The terminal workflow was exercised with temporary student data. CSV data was reloaded and the report text file was checked. The automated tests cover exception and boundary cases; run the application locally to perform final user acceptance checks.
