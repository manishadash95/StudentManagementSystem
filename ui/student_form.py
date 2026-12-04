
from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QComboBox,
    QDateEdit, QFormLayout
)

from PyQt5.QtCore import QDate
from student import (
    add_student,
    get_all_students,
    search_student,
    update_student,
    delete_student
)


class StudentForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Management")
        self.setMinimumSize(950, 650)

        self.selected_student_id = None

        self.create_screen()
        self.load_students()

    def create_screen(self):

        main_layout = QVBoxLayout()

        heading = QLabel("STUDENT MANAGEMENT")
        heading.setStyleSheet(
            "font-size: 24px; font-weight: bold; color: #2457A7;"
        )

        main_layout.addWidget(heading)

        # Student input fields
        form_layout = QFormLayout()

        self.code_input = QLineEdit()
        self.name_input = QLineEdit()

        self.dob_input = QDateEdit()
        self.dob_input.setCalendarPopup(True)
        self.dob_input.setDisplayFormat("yyyy-MM-dd")
        self.dob_input.setDate(QDate.currentDate())

        self.gender_input = QComboBox()
        self.gender_input.addItems(["Select Gender", "Male", "Female", "Other"])

        self.email_input = QLineEdit()
        self.phone_input = QLineEdit()

        form_layout.addRow("Student Code:", self.code_input)
        form_layout.addRow("Student Name:", self.name_input)
        form_layout.addRow("Date of Birth:", self.dob_input)
        form_layout.addRow("Gender:", self.gender_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Phone:", self.phone_input)

        main_layout.addLayout(form_layout)

        # Buttons
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Student")
        self.update_button = QPushButton("Update Student")
        self.delete_button = QPushButton("Delete Student")
        self.clear_button = QPushButton("Clear")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(button_layout)

        # Search field
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by student code or student name"
        )

        self.search_button = QPushButton("Search")
        self.show_all_button = QPushButton("Show All")

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_button)
        search_layout.addWidget(self.show_all_button)

        main_layout.addLayout(search_layout)

        # Student table
        self.table = QTableWidget()

        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Student Code",
            "Student Name",
            "Date of Birth",
            "Gender",
            "Email",
            "Phone"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

        # Button actions
        self.add_button.clicked.connect(self.add_record)
        self.update_button.clicked.connect(self.update_record)
        self.delete_button.clicked.connect(self.delete_record)
        self.clear_button.clicked.connect(self.clear_fields)
        self.search_button.clicked.connect(self.search_records)
        self.show_all_button.clicked.connect(self.load_students)

        self.table.cellClicked.connect(self.select_student)

    # Add student
    def add_record(self):

        code = self.code_input.text().strip()
        name = self.name_input.text().strip()
        dob = self.dob_input.date().toString("yyyy-MM-dd")
        gender = self.gender_input.currentText()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()

        if not code or not name:
            QMessageBox.warning(
                self, "Validation Error",
                "Student Code and Student Name are required."
            )
            return

        if gender == "Select Gender":
            QMessageBox.warning(
                self, "Validation Error", "Please select gender."
            )
            return

        if email and ("@" not in email or "." not in email.split("@")[-1]):
            QMessageBox.warning(
                self, "Validation Error", "Please enter a valid email."
            )
            return

        if phone and (not phone.isdigit() or not 7 <= len(phone) <= 15):
            QMessageBox.warning(
                self, "Validation Error",
                "Phone number must contain 7 to 15 digits."
            )
            return

        success, message = add_student(
            code, name, dob, gender, email, phone
        )

        if success:
            QMessageBox.information(self, "Success", message)
            self.clear_fields()
            self.load_students()
        else:
            QMessageBox.critical(self, "Error", message)

    # Load all students
    def load_students(self):

        students = get_all_students()
        self.display_students(students)

    # Display students in table
    def display_students(self, students):

        self.table.setRowCount(0)

        for row_number, student in enumerate(students):

            self.table.insertRow(row_number)

            for column_number, value in enumerate(student):

                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )

                self.table.setItem(
                    row_number, column_number, item
                )

        self.table.resizeColumnsToContents()

    # Search student
    def search_records(self):

        keyword = self.search_input.text().strip()

        if not keyword:
            self.load_students()
            return

        students = search_student(keyword)

        self.display_students(students)

    # Select student from table
    def select_student(self, row, column):

        self.selected_student_id = int(
            self.table.item(row, 0).text()
        )

        self.code_input.setText(
            self.table.item(row, 1).text()
        )

        self.name_input.setText(
            self.table.item(row, 2).text()
        )

        dob = self.table.item(row, 3).text()

        if dob:
            self.dob_input.setDate(
                QDate.fromString(dob, "yyyy-MM-dd")
            )

        gender = self.table.item(row, 4).text()

        index = self.gender_input.findText(gender)

        if index >= 0:
            self.gender_input.setCurrentIndex(index)

        self.email_input.setText(
            self.table.item(row, 5).text()
        )

        self.phone_input.setText(
            self.table.item(row, 6).text()
        )

    # Update student
    def update_record(self):

        if self.selected_student_id is None:
            QMessageBox.warning(
                self, "Warning", "Please select a student from the table."
            )
            return

        code = self.code_input.text().strip()
        name = self.name_input.text().strip()
        dob = self.dob_input.date().toString("yyyy-MM-dd")
        gender = self.gender_input.currentText()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()

        if not code or not name or gender == "Select Gender":
            QMessageBox.warning(
                self, "Validation Error",
                "Please fill in the required fields."
            )
            return

        if email and ("@" not in email or "." not in email.split("@")[-1]):
            QMessageBox.warning(
                self, "Validation Error", "Please enter a valid email."
            )
            return

        if phone and (not phone.isdigit() or not 7 <= len(phone) <= 15):
            QMessageBox.warning(
                self, "Validation Error",
                "Phone number must contain 7 to 15 digits."
            )
            return

        success, message = update_student(
            self.selected_student_id,
            code, name, dob, gender, email, phone
        )

        if success:
            QMessageBox.information(self, "Success", message)
            self.clear_fields()
            self.load_students()
        else:
            QMessageBox.critical(self, "Error", message)

    # Delete student
    def delete_record(self):

        if self.selected_student_id is None:
            QMessageBox.warning(
                self, "Warning", "Please select a student first."
            )
            return

        answer = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this student?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            success, message = delete_student(
                self.selected_student_id
            )

            if success:
                QMessageBox.information(self, "Success", message)
                self.clear_fields()
                self.load_students()
            else:
                QMessageBox.critical(self, "Error", message)

    # Clear input fields
    def clear_fields(self):

        self.selected_student_id = None

        self.code_input.clear()
        self.name_input.clear()
        self.dob_input.setDate(QDate.currentDate())
        self.gender_input.setCurrentIndex(0)
        self.email_input.clear()
        self.phone_input.clear()
