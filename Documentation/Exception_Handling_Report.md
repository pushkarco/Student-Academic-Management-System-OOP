# Exception Handling Report

| Condition | Handling |
|---|---|
| Empty roll number, name or department | ValueError |
| Duplicate roll number | ValueError |
| Marks outside 0–100 | ValueError |
| Negative attendance or attended > total | ValueError |
| Missing student record | KeyError |
| Unknown CSV file | ValueError |
| File read/write issue | OSError |
| Invalid numeric input in CLI | ValueError |

The command-line loop catches expected input, record and file errors and continues running.
