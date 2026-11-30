import sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Source_Code"))
from models import Person, Student, Subject, Examination, Attendance, AcademicRecord
from academic_system import AcademicSystem


class ModelTests(unittest.TestCase):
    def test_student_inherits_person(self):
        self.assertIsInstance(Student("1", "Asha", "AIDS"), Person)

    def test_person_is_abstract(self):
        with self.assertRaises(TypeError): Person("Someone")

    def test_student_validation(self):
        with self.assertRaises(ValueError): Student("", "Asha", "AIDS")
        with self.assertRaises(ValueError): Student("1", "", "AIDS")

    def test_encapsulated_roll_number(self):
        student = Student("1", "Asha", "AIDS")
        self.assertEqual(student.roll_number, "1")
        self.assertFalse(hasattr(student, "__roll_number"))

    def test_subject_mark_boundary(self):
        subject = Subject("Maths", 0)
        self.assertEqual(subject.marks, 0)
        subject.marks = 100
        self.assertEqual(subject.marks, 100)

    def test_subject_invalid_mark(self):
        with self.assertRaises(ValueError): Subject("Maths", 101)

    def test_examination_average_grade(self):
        exam = Examination()
        exam.set_mark("Python", 80)
        exam.set_mark("Maths", 100)
        self.assertEqual(exam.calculate_average(), 90)
        self.assertEqual(exam.calculate_grade(), "A+")

    def test_examination_invalid_mark(self):
        with self.assertRaises(ValueError): Examination().set_mark("Python", -1)

    def test_attendance_percentage(self):
        self.assertEqual(Attendance(8, 10).calculate_percentage(), 80)

    def test_attendance_validation(self):
        with self.assertRaises(ValueError): Attendance(11, 10)

    def test_polymorphic_summaries(self):
        components = [Examination(), Attendance(3, 4)]
        self.assertIsInstance(components[0], AcademicRecord)
        self.assertIsInstance(components[1], AcademicRecord)
        self.assertIn("Grade:", components[0].summary())
        self.assertIn("75.00%", components[1].summary())


class SystemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.system = AcademicSystem(Path(self.temp.name) / "Student_Data")

    def tearDown(self):
        self.temp.cleanup()

    def test_add_and_search_student(self):
        self.system.add_student("101", "Asha", "AIDS")
        self.assertEqual(self.system.search_student("101").name, "Asha")

    def test_duplicate_student(self):
        self.system.add_student("101", "Asha", "AIDS")
        with self.assertRaises(ValueError): self.system.add_student("101", "Ravi", "AIDS")

    def test_search_missing_student(self):
        with self.assertRaises(KeyError): self.system.search_student("999")

    def test_update_student(self):
        self.system.add_student("101", "Asha", "AIDS")
        self.system.update_student("101", name="Asha Patil")
        self.assertEqual(self.system.search_student("101").name, "Asha Patil")

    def test_delete_student(self):
        self.system.add_student("101", "Asha", "AIDS")
        self.system.delete_student("101")
        self.assertNotIn("101", self.system.students)

    def test_marks_and_attendance_file_persistence(self):
        self.system.add_student("101", "Asha", "AIDS")
        self.system.enter_marks("101", "Python", 88)
        self.system.record_attendance("101", 9, 10)
        reloaded = AcademicSystem(Path(self.temp.name) / "Student_Data")
        student = reloaded.search_student("101")
        self.assertEqual(student.examination.marks["Python"], 88)
        self.assertEqual(student.subjects["Python"].marks, 88)
        self.assertEqual(student.calculate_average(), 88)
        self.assertEqual(student.attendance.calculate_percentage(), 90)

    def test_report_generation(self):
        self.system.add_student("101", "Asha", "AIDS")
        self.system.enter_marks("101", "Python", 90)
        report = self.system.generate_report("101")
        self.assertIn("STUDENT ACADEMIC REPORT", report)
        self.assertIn("Grade: A+", report)
        report_path = Path(self.temp.name) / "Reports" / "report_101.txt"
        self.assertTrue(report_path.exists())
        self.assertIn("STUDENT ACADEMIC REPORT", report_path.read_text(encoding="utf-8"))

    def test_invalid_attendance_inputs(self):
        self.system.add_student("101", "Asha", "AIDS")
        with self.assertRaises(ValueError): self.system.record_attendance("101", 12, 10)


if __name__ == "__main__":
    unittest.main()
