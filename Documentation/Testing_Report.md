# Testing Report

Run from the repository root:
```bash
python -m unittest discover -s Tests -v
```

The test suite includes 19 automated tests. Run the command locally and record the actual output and date before submission.

| Testing area | Coverage |
|---|---|
| Functional | Student creation, search, update, delete, marks, grades, attendance and report |
| OOP | Abstract base classes, inheritance, encapsulation and polymorphic summaries |
| Exception | Invalid marks, invalid attendance, duplicates and missing records |
| Boundary | 0 and 100 marks; attended sessions cannot exceed total |
| File | CSV creation, save and reload |
| Integration | Reload student with associated marks and attendance |

Also perform user testing by running the menu, checking displayed output and retrying after invalid input. Record debugging actions and retest after corrections.
