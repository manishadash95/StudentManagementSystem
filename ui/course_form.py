
from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QFormLayout
)

from course import (
    add_course,
    get_all_courses,
    search_course,
    update_course,
    delete_course
)


class CourseForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Course Management")
        self.setMinimumSize(900, 600)

        self.selected_course_id = None

        self.create_screen()
        self.load_courses()

    def create_screen(self):

        main_layout = QVBoxLayout()

        heading = QLabel("COURSE MANAGEMENT")
        heading.setStyleSheet(
            "font-size: 24px; font-weight: bold; color: #2457A7;"
        )

        main_layout.addWidget(heading)

        # Course input fields
        form_layout = QFormLayout()

        self.code_input = QLineEdit()
        self.name_input = QLineEdit()
        self.duration_input = QLineEdit()
        self.fee_input = QLineEdit()

        form_layout.addRow("Course Code:", self.code_input)
        form_layout.addRow("Course Name:", self.name_input)
        form_layout.addRow("Duration:", self.duration_input)
        form_layout.addRow("Course Fee:", self.fee_input)

        main_layout.addLayout(form_layout)

        # Buttons
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Course")
        self.update_button = QPushButton("Update Course")
        self.delete_button = QPushButton("Delete Course")
        self.clear_button = QPushButton("Clear")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(button_layout)

        # Search
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by course code or course name"
        )

        self.search_button = QPushButton("Search")
        self.show_all_button = QPushButton("Show All")

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_button)
        search_layout.addWidget(self.show_all_button)

        main_layout.addLayout(search_layout)

        # Course table
        self.table = QTableWidget()

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "Course ID",
            "Course Code",
            "Course Name",
            "Duration",
            "Course Fee"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

        # Button connections
        self.add_button.clicked.connect(self.add_record)
        self.update_button.clicked.connect(self.update_record)
        self.delete_button.clicked.connect(self.delete_record)
        self.clear_button.clicked.connect(self.clear_fields)
        self.search_button.clicked.connect(self.search_records)
        self.show_all_button.clicked.connect(self.load_courses)

        self.table.cellClicked.connect(self.select_course)

    # Add course
    def add_record(self):

        code = self.code_input.text().strip()
        name = self.name_input.text().strip()
        duration = self.duration_input.text().strip()
        fee = self.fee_input.text().strip()

        if not code or not name:
            QMessageBox.warning(
                self, "Warning",
                "Course code and course name are required."
            )
            return

        try:
            fee = float(fee)

            if fee < 0:
                raise ValueError

        except ValueError:
            QMessageBox.warning(
                self, "Invalid Fee",
                "Please enter a valid non-negative course fee."
            )
            return

        success, message = add_course(
            code, name, duration, fee
        )

        if success:
            QMessageBox.information(self, "Success", message)
            self.clear_fields()
            self.load_courses()
        else:
            QMessageBox.critical(self, "Error", message)

    # Load courses
    def load_courses(self):

        courses = get_all_courses()
        self.display_courses(courses)

    # Display courses
    def display_courses(self, courses):

        self.table.setRowCount(0)

        for row_number, course in enumerate(courses):

            self.table.insertRow(row_number)

            for column_number, value in enumerate(course):

                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )

                self.table.setItem(
                    row_number, column_number, item
                )

        self.table.resizeColumnsToContents()

    # Search courses
    def search_records(self):

        keyword = self.search_input.text().strip()

        if not keyword:
            self.load_courses()
            return

        courses = search_course(keyword)
        self.display_courses(courses)

    # Select course
    def select_course(self, row, column):

        self.selected_course_id = int(
            self.table.item(row, 0).text()
        )

        self.code_input.setText(
            self.table.item(row, 1).text()
        )

        self.name_input.setText(
            self.table.item(row, 2).text()
        )

        self.duration_input.setText(
            self.table.item(row, 3).text()
        )

        self.fee_input.setText(
            self.table.item(row, 4).text()
        )

    # Update course
    def update_record(self):

        if self.selected_course_id is None:
            QMessageBox.warning(
                self, "Warning",
                "Please select a course from the table."
            )
            return

        code = self.code_input.text().strip()
        name = self.name_input.text().strip()
        duration = self.duration_input.text().strip()
        fee = self.fee_input.text().strip()

        if not code or not name:
            QMessageBox.warning(
                self, "Warning",
                "Course code and course name are required."
            )
            return

        try:
            fee = float(fee)

            if fee < 0:
                raise ValueError

        except ValueError:
            QMessageBox.warning(
                self, "Invalid Fee",
                "Please enter a valid non-negative course fee."
            )
            return

        success, message = update_course(
            self.selected_course_id,
            code, name, duration, fee
        )

        if success:
            QMessageBox.information(self, "Success", message)
            self.clear_fields()
            self.load_courses()
        else:
            QMessageBox.critical(self, "Error", message)

    # Delete course
    def delete_record(self):

        if self.selected_course_id is None:
            QMessageBox.warning(
                self, "Warning",
                "Please select a course first."
            )
            return

        answer = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this course?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            success, message = delete_course(
                self.selected_course_id
            )

            if success:
                QMessageBox.information(self, "Success", message)
                self.clear_fields()
                self.load_courses()
            else:
                QMessageBox.critical(self, "Error", message)

    # Clear fields
    def clear_fields(self):

        self.selected_course_id = None

        self.code_input.clear()
        self.name_input.clear()
        self.duration_input.clear()
        self.fee_input.clear()
