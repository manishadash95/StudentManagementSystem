
import sys

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

from PyQt5.QtCore import Qt

from ui.student_form import StudentForm
from ui.course_form import CourseForm
from ui.enrolment_form import EnrolmentForm
from ui.results_form import ResultsForm
from ui.reports_form import ReportsForm


class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Management System")
        self.setMinimumSize(850, 550)

        # Store opened windows
        self.student_window = None
        self.course_window = None
        self.enrolment_window = None
        self.results_window = None
        self.reports_window = None

        self.create_dashboard()

    # Create dashboard screen
    def create_dashboard(self):

        main_layout = QVBoxLayout()

        heading = QLabel("STUDENT MANAGEMENT SYSTEM")

        heading.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #2457A7;
            padding: 20px;
        """)

        heading.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(heading)

        welcome = QLabel(
            "Welcome to the Student Management Dashboard"
        )

        welcome.setStyleSheet("""
            font-size: 18px;
            color: #555555;
            padding: 10px;
        """)

        welcome.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(welcome)

        # Create buttons
        self.student_button = QPushButton("Student Management")
        self.course_button = QPushButton("Course Management")
        self.enrolment_button = QPushButton("Student Enrolment")
        self.results_button = QPushButton("Student Results")
        self.reports_button = QPushButton("Reports and Analytics")

        buttons = [
            self.student_button,
            self.course_button,
            self.enrolment_button,
            self.results_button,
            self.reports_button
        ]

        # Button design
        for button in buttons:

            button.setMinimumHeight(55)

            button.setStyleSheet("""
                QPushButton {
                    background-color: #2457A7;
                    color: white;
                    font-size: 16px;
                    font-weight: bold;
                    border-radius: 8px;
                    padding: 10px;
                }

                QPushButton:hover {
                    background-color: #163D78;
                }

                QPushButton:pressed {
                    background-color: #102D59;
                }
            """)

            main_layout.addWidget(button)

        # Connect buttons
        self.student_button.clicked.connect(self.open_students)
        self.course_button.clicked.connect(self.open_courses)
        self.enrolment_button.clicked.connect(self.open_enrolment)
        self.results_button.clicked.connect(self.open_results)
        self.reports_button.clicked.connect(self.open_reports)

        self.setLayout(main_layout)

    # Open Student Management
    def open_students(self):

        self.student_window = StudentForm()
        self.student_window.show()

    # Open Course Management
    def open_courses(self):

        self.course_window = CourseForm()
        self.course_window.show()

    # Open Student Enrolment
    def open_enrolment(self):

        self.enrolment_window = EnrolmentForm()
        self.enrolment_window.show()

    # Open Student Results
    def open_results(self):

        self.results_window = ResultsForm()
        self.results_window.show()

    # Open Reports and Analytics
    def open_reports(self):

        self.reports_window = ReportsForm()
        self.reports_window.show()


# Run dashboard
if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = Dashboard()
    window.show()

    sys.exit(app.exec_())
