
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QComboBox,
    QDateEdit, QTableWidget, QTableWidgetItem,
    QMessageBox, QFormLayout
)

from PyQt5.QtCore import QDate

from enrolment import (
    get_students_for_enrolment,
    get_courses_for_enrolment,
    add_enrolment,
    get_all_enrolments,
    delete_enrolment
)


class EnrolmentForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Enrolment Management")
        self.setMinimumSize(950, 600)

        self.selected_enrolment_id = None

        self.create_screen()
        self.load_dropdowns()
        self.load_enrolments()

    # Create screen
    def create_screen(self):

        main_layout = QVBoxLayout()

        heading = QLabel("STUDENT ENROLMENT MANAGEMENT")

        heading.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #2457A7;
            padding: 10px;
        """)

        main_layout.addWidget(heading)

        # Form fields
        form_layout = QFormLayout()

        self.student_combo = QComboBox()
        self.course_combo = QComboBox()

        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("yyyy-MM-dd")
        self.date_input.setDate(QDate.currentDate())

        form_layout.addRow("Select Student:", self.student_combo)
        form_layout.addRow("Select Course:", self.course_combo)
        form_layout.addRow("Enrolment Date:", self.date_input)

        main_layout.addLayout(form_layout)

        # Buttons
        button_layout = QHBoxLayout()

        self.enrol_button = QPushButton("Enrol Student")
        self.delete_button = QPushButton("Delete Enrolment")
        self.refresh_button = QPushButton("Refresh")
        self.clear_button = QPushButton("Clear")

        button_layout.addWidget(self.enrol_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.refresh_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(button_layout)

        # Enrolment table
        self.table = QTableWidget()

        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "Enrolment ID",
            "Student Code",
            "Student Name",
            "Course Code",
            "Course Name",
            "Enrolment Date"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

        # Button connections
        self.enrol_button.clicked.connect(self.enrol_student)
        self.delete_button.clicked.connect(self.delete_record)
        self.refresh_button.clicked.connect(self.refresh_data)
        self.clear_button.clicked.connect(self.clear_fields)

        self.table.cellClicked.connect(self.select_enrolment)

    # Load students and courses
    def load_dropdowns(self):

        self.student_combo.clear()
        self.course_combo.clear()

        students = get_students_for_enrolment()
        courses = get_courses_for_enrolment()

        for student in students:

            student_id, student_code, student_name = student

            self.student_combo.addItem(
                student_code + " - " + student_name,
                student_id
            )

        for course in courses:

            course_id, course_code, course_name = course

            self.course_combo.addItem(
                course_code + " - " + course_name,
                course_id
            )

    # Enrol student
    def enrol_student(self):

        student_id = self.student_combo.currentData()
        course_id = self.course_combo.currentData()

        enrolment_date = self.date_input.date().toString(
            "yyyy-MM-dd"
        )

        if student_id is None:
            QMessageBox.warning(
                self, "Warning",
                "Please add a student first."
            )
            return

        if course_id is None:
            QMessageBox.warning(
                self, "Warning",
                "Please add a course first."
            )
            return

        success, message = add_enrolment(
            student_id,
            course_id,
            enrolment_date
        )

        if success:

            QMessageBox.information(
                self, "Success", message
            )

            self.clear_fields()
            self.load_enrolments()

        else:

            QMessageBox.critical(
                self, "Enrolment Error", message
            )

    # Load enrolments
    def load_enrolments(self):

        enrolments = get_all_enrolments()

        self.display_enrolments(enrolments)

    # Display enrolments
    def display_enrolments(self, enrolments):

        self.table.setRowCount(0)

        for row_number, enrolment in enumerate(enrolments):

            self.table.insertRow(row_number)

            for column_number, value in enumerate(enrolment):

                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )

                self.table.setItem(
                    row_number,
                    column_number,
                    item
                )

        self.table.resizeColumnsToContents()

    # Select enrolment
    def select_enrolment(self, row, column):

        self.selected_enrolment_id = int(
            self.table.item(row, 0).text()
        )

    # Delete enrolment
    def delete_record(self):

        if self.selected_enrolment_id is None:

            QMessageBox.warning(
                self, "Warning",
                "Please select an enrolment from the table."
            )

            return

        answer = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this enrolment?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            success, message = delete_enrolment(
                self.selected_enrolment_id
            )

            if success:

                QMessageBox.information(
                    self, "Success", message
                )

                self.clear_fields()
                self.load_enrolments()

            else:

                QMessageBox.critical(
                    self, "Error", message
                )

    # Refresh data
    def refresh_data(self):

        self.load_dropdowns()
        self.load_enrolments()

    # Clear fields
    def clear_fields(self):

        self.selected_enrolment_id = None

        self.student_combo.setCurrentIndex(0)
        self.course_combo.setCurrentIndex(0)
        self.date_input.setDate(QDate.currentDate())
