"""CSV storage for student, subject, examination and attendance records."""
import csv
from pathlib import Path


class CSVStorage:
    HEADERS = {
        "students.csv": ["roll_number", "name", "department"],
        "subjects.csv": ["roll_number", "subject_name"],
        "examinations.csv": ["roll_number", "subject_name", "marks"],
        "attendance.csv": ["roll_number", "attended", "total"],
    }

    def __init__(self, data_folder):
        self.data_folder = Path(data_folder)
        self.data_folder.mkdir(parents=True, exist_ok=True)
        for filename, headers in self.HEADERS.items():
            path = self.data_folder / filename
            if not path.exists():
                self._write_rows(filename, [], headers)

    def _write_rows(self, filename, rows, headers=None):
        headers = headers or self.HEADERS[filename]
        path = self.data_folder / filename
        temporary = path.with_suffix(".csv.tmp")
        with temporary.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)
        temporary.replace(path)

    def read(self, filename):
        if filename not in self.HEADERS:
            raise ValueError("Unknown CSV data file.")
        path = self.data_folder / filename
        if not path.exists():
            self._write_rows(filename, [])
        with path.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    def write(self, filename, rows):
        if filename not in self.HEADERS:
            raise ValueError("Unknown CSV data file.")
        self._write_rows(filename, rows)

    def append(self, filename, row):
        rows = self.read(filename)
        rows.append(row)
        self.write(filename, rows)
