"""Object-oriented models for student academic information."""
from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract base class for people in the academic system."""
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        value = str(value).strip()
        if not value:
            raise ValueError("Name cannot be empty.")
        self.__name = value

    @abstractmethod
    def get_details(self) -> str:
        """Return a readable description of the person."""


class Student(Person):
    """Student details and the student's academic records."""
    def __init__(self, roll_number: str, name: str, department: str):
        super().__init__(name)
        roll_number = str(roll_number).strip()
        department = str(department).strip()
        if not roll_number:
            raise ValueError("Roll number cannot be empty.")
        if not department:
            raise ValueError("Department cannot be empty.")
        self.__roll_number = roll_number
        self.department = department
        self.subjects: dict[str, Subject] = {}
        self.examination = Examination()
        self.attendance = Attendance()

    @property
    def roll_number(self) -> str:
        return self.__roll_number

    @property
    def department(self) -> str:
        return self.__department

    @department.setter
    def department(self, value: str) -> None:
        value = str(value).strip()
        if not value:
            raise ValueError("Department cannot be empty.")
        self.__department = value

    def add_subject(self, subject: "Subject") -> None:
        if subject.name in self.subjects:
            raise ValueError("Subject already exists for this student.")
        self.subjects[subject.name] = subject

    def calculate_average(self) -> float:
        """Return the student's average examination mark."""
        return self.examination.calculate_average()

    def display_report(self) -> str:
        """Return the student's academic details and record summaries."""
        subject_lines = [
            f"{name}: {mark:.2f}/100"
            for name, mark in self.examination.marks.items()
        ]
        return "\n".join([
            "STUDENT ACADEMIC REPORT",
            "=======================",
            self.get_details(),
            "",
            "Subject Marks:",
            *(subject_lines or ["No marks entered."]),
            "",
            self.examination.summary(),
            self.attendance.summary()
        ])

    def get_details(self) -> str:
        return f"Roll Number: {self.roll_number} | Name: {self.name} | Department: {self.department}"


class Subject:
    """A subject and its mark for one student."""
    def __init__(self, name: str, marks: float | None = None):
        name = str(name).strip()
        if not name:
            raise ValueError("Subject name cannot be empty.")
        self.__name = name
        self.marks = marks

    @property
    def name(self) -> str:
        return self.__name

    @property
    def marks(self) -> float | None:
        return self.__marks

    @marks.setter
    def marks(self, value: float | None) -> None:
        if value is None or value == "":
            self.__marks = None
            return
        number = float(value)
        if not 0 <= number <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks = number


class AcademicRecord(ABC):
    """Abstract interface shared by academic record types."""
    @abstractmethod
    def summary(self) -> str:
        """Return the record's summary."""


class Examination(AcademicRecord):
    """Marks and examination result calculations."""
    def __init__(self):
        self.__marks: dict[str, float] = {}

    @property
    def marks(self) -> dict[str, float]:
        return self.__marks.copy()

    def set_mark(self, subject: str, marks: float) -> None:
        subject = str(subject).strip()
        if not subject:
            raise ValueError("Subject name cannot be empty.")
        marks = float(marks)
        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks[subject] = marks

    def calculate_average(self) -> float:
        return sum(self.__marks.values()) / len(self.__marks) if self.__marks else 0.0

    def calculate_grade(self) -> str:
        average = self.calculate_average()
        if average >= 90: return "A+"
        if average >= 80: return "A"
        if average >= 70: return "B"
        if average >= 60: return "C"
        if average >= 50: return "D"
        return "F"

    def summary(self) -> str:
        return f"Examination average: {self.calculate_average():.2f} | Grade: {self.calculate_grade()}"


class Attendance(AcademicRecord):
    """Attendance session counts and percentage calculation."""
    def __init__(self, attended: int = 0, total: int = 0):
        self.__attended = 0
        self.__total = 0
        self.record_sessions(attended, total)

    @property
    def attended(self) -> int:
        return self.__attended

    @property
    def total(self) -> int:
        return self.__total

    def record_sessions(self, attended: int, total: int) -> None:
        attended, total = int(attended), int(total)
        if attended < 0 or total < 0:
            raise ValueError("Attendance counts cannot be negative.")
        if attended > total:
            raise ValueError("Attended sessions cannot exceed total sessions.")
        self.__attended, self.__total = attended, total

    def calculate_percentage(self) -> float:
        return self.__attended / self.__total * 100 if self.__total else 0.0

    def summary(self) -> str:
        return f"Attendance: {self.__attended}/{self.__total} sessions | {self.calculate_percentage():.2f}%"
