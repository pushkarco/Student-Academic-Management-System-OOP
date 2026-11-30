"""Command-line interface for the OOP Student Academic Management System."""
from pathlib import Path
from academic_system import AcademicSystem


def main():
    system = AcademicSystem(Path(__file__).resolve().parents[1] / "Student_Data")
    while True:
        print("\n===== STUDENT ACADEMIC MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Add Subject and Enter Marks")
        print("6. Calculate Average and Grade")
        print("7. Record Attendance")
        print("8. Generate Academic Report")
        print("9. Exit")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                system.add_student(input("Roll number: "), input("Student name: "), input("Department: "))
                print("Student added successfully.")
            elif choice == "2":
                print(system.search_student(input("Roll number: ")).get_details())
            elif choice == "3":
                roll = input("Roll number: ")
                name = input("New name (Enter to keep current): ").strip()
                department = input("New department (Enter to keep current): ").strip()
                system.update_student(roll, name or None, department or None)
                print("Student record updated.")
            elif choice == "4":
                system.delete_student(input("Roll number: "))
                print("Student record deleted.")
            elif choice == "5":
                roll, subject = input("Roll number: "), input("Subject name: ")
                system.enter_marks(roll, subject, float(input("Marks (0-100): ")))
                print("Subject and marks saved.")
            elif choice == "6":
                print(system.search_student(input("Roll number: ")).examination.summary())
            elif choice == "7":
                roll = input("Roll number: ")
                system.record_attendance(roll, int(input("Sessions attended: ")), int(input("Total sessions: ")))
                print("Attendance saved.")
            elif choice == "8":
                roll = input("Roll number: ").strip()
                print(system.generate_report(roll))
                safe_roll = "".join(char if char.isalnum() or char in "_-" else "_" for char in roll)
                print("Report saved at:", system.reports_folder / f"report_{safe_roll}.txt")
            elif choice == "9":
                system.save_students()
                print("Records saved. Exiting.")
                break
            else:
                print("Invalid menu choice. Select a number from 1 to 9.")
        except (ValueError, KeyError, OSError) as error:
            print("Unable to complete operation:", error)


if __name__ == "__main__":
    main()
