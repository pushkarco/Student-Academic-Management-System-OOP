"""Academic system operations and CSV and text-file persistence integration."""
import re
from pathlib import Path
from models import Student, Subject
from storage import CSVStorage


class AcademicSystem:
    def __init__(self, data_folder):
        self.storage = CSVStorage(data_folder)
        self.reports_folder = Path(data_folder).parent / "Reports"
        self.reports_folder.mkdir(parents=True, exist_ok=True)
        self.students = {}
        self.load_students()

    def load_students(self):
        self.students = {}
        for row in self.storage.read("students.csv"):
            student = Student(row["roll_number"], row["name"], row["department"])
            self.students[student.roll_number] = student
        for row in self.storage.read("subjects.csv"):
            student = self.students.get(row["roll_number"])
            if student:
                student.add_subject(Subject(row["subject_name"]))
        for row in self.storage.read("examinations.csv"):
            student = self.students.get(row["roll_number"])
            if student:
                marks = float(row["marks"])
                student.examination.set_mark(row["subject_name"], marks)
                if row["subject_name"] not in student.subjects:
                    student.add_subject(Subject(row["subject_name"]))
                student.subjects[row["subject_name"]].marks = marks
        for row in self.storage.read("attendance.csv"):
            student = self.students.get(row["roll_number"])
            if student:
                student.attendance.record_sessions(int(row["attended"]), int(row["total"]))
        return self.students

    def save_students(self):
        student_rows, subject_rows, exam_rows, attendance_rows = [], [], [], []
        for student in self.students.values():
            student_rows.append({"roll_number": student.roll_number, "name": student.name, "department": student.department})
            for subject in student.subjects.values():
                subject_rows.append({"roll_number": student.roll_number, "subject_name": subject.name})
            for subject, marks in student.examination.marks.items():
                exam_rows.append({"roll_number": student.roll_number, "subject_name": subject, "marks": marks})
            attendance_rows.append({"roll_number": student.roll_number, "attended": student.attendance.attended, "total": student.attendance.total})
        self.storage.write("students.csv", student_rows)
        self.storage.write("subjects.csv", subject_rows)
        self.storage.write("examinations.csv", exam_rows)
        self.storage.write("attendance.csv", attendance_rows)

    def add_student(self, roll_number, name, department):
        roll_number = str(roll_number).strip()
        if roll_number in self.students:
            raise ValueError("A student with this roll number already exists.")
        student = Student(roll_number, name, department)
        self.students[roll_number] = student
        self.save_students()
        return student

    def search_student(self, roll_number):
        student = self.students.get(str(roll_number).strip())
        if student is None:
            raise KeyError("Student record not found.")
        return student

    def update_student(self, roll_number, name=None, department=None):
        student = self.search_student(roll_number)
        if name is not None: student.name = name
        if department is not None: student.department = department
        self.save_students()
        return student

    def delete_student(self, roll_number):
        self.search_student(roll_number)
        del self.students[str(roll_number).strip()]
        self.save_students()

    def add_subject(self, roll_number, subject_name):
        student = self.search_student(roll_number)
        subject = Subject(subject_name)
        student.add_subject(subject)
        self.save_students()
        return subject

    def enter_marks(self, roll_number, subject_name, marks):
        student = self.search_student(roll_number)
        if subject_name not in student.subjects:
            student.add_subject(Subject(subject_name))
        student.examination.set_mark(subject_name, marks)
        student.subjects[subject_name].marks = marks
        self.save_students()

    def record_attendance(self, roll_number, attended, total):
        student = self.search_student(roll_number)
        student.attendance.record_sessions(attended, total)
        self.save_students()

    def generate_report(self, roll_number):
        student = self.search_student(roll_number)
        report = student.display_report()
        safe_roll = re.sub(r"[^A-Za-z0-9_-]", "_", student.roll_number)
        report_path = self.reports_folder / f"report_{safe_roll}.txt"
        report_path.write_text(report, encoding="utf-8")
        return report
