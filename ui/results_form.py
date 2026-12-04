
from PyQt5.QtWidgets import (
    QWidget, QLabel, QComboBox, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QMessageBox,
    QHeaderView
)
from PyQt5.QtCore import Qt

from results import (
    get_enrolments_for_results,
    add_result,
    get_all_results,
    update_result,
    delete_result
)


class ResultsForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Results Management")
        self.setMinimumSize(1100, 650)

        self.selected_marks_id = None

        self.create_ui()
        self.load_enrolments()
        self.load_results()

    def create_ui(self):

        main_layout = QVBoxLayout()

        heading = QLabel("Student Results Management")
        heading.setAlignment(Qt.AlignCenter)
        heading.setStyleSheet(
            "font-size: 24px; font-weight: bold; padding: 10px;"
        )

        main_layout.addWidget(heading)

        # Enrolment dropdown
        self.enrolment_combo = QComboBox()

        # Marks fields
        self.obtained_input = QLineEdit()
        self.obtained_input.setPlaceholderText("Enter obtained marks")

        self.maximum_input = QLineEdit()
        self.maximum_input.setPlaceholderText("Enter maximum marks")

        main_layout.addWidget(QLabel("Select Student and Course:"))
        main_layout.addWidget(self.enrolment_combo)

        main_layout.addWidget(QLabel("Marks Obtained:"))
        main_layout.addWidget(self.obtained_input)

        main_layout.addWidget(QLabel("Maximum Marks:"))
        main_layout.addWidget(self.maximum_input)

        # Buttons
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Result")
        self.update_button = QPushButton("Update Result")
        self.delete_button = QPushButton("Delete Result")
        self.clear_button = QPushButton("Clear")
        self.refresh_button = QPushButton("Refresh")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.refresh_button)

        main_layout.addLayout(button_layout)

        # Results table
        self.table = QTableWidget()

        self.table.setColumnCount(10)

        self.table.setHorizontalHeaderLabels([
            "Marks ID",
            "Enrolment ID",
            "Student Code",
            "Student Name",
            "Course Code",
            "Course Name",
            "Obtained Marks",
            "Maximum Marks",
            "Percentage",
            "Grade"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeToContents
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

        # Button connections
        self.add_button.clicked.connect(self.add_result_record)
        self.update_button.clicked.connect(self.update_result_record)
        self.delete_button.clicked.connect(self.delete_result_record)
        self.clear_button.clicked.connect(self.clear_fields)
        self.refresh_button.clicked.connect(self.refresh_data)

        self.table.cellClicked.connect(self.select_result)

    # Load student enrolments into dropdown
    def load_enrolments(self):

        self.enrolment_combo.clear()

        enrolments = get_enrolments_for_results()

        for row in enrolments:

            enrolment_id = row[0]
            student_code = row[1]
            student_name = row[2]
            course_code = row[3]
            course_name = row[4]

            display_text = (
                f"{student_code} - {student_name} | "
                f"{course_code} - {course_name}"
            )

            self.enrolment_combo.addItem(
                display_text,
                enrolment_id
            )

    # Add result
    def add_result_record(self):

        enrolment_id = self.enrolment_combo.currentData()

        obtained = self.obtained_input.text().strip()
        maximum = self.maximum_input.text().strip()

        if enrolment_id is None:
            QMessageBox.warning(
                self, "Warning", "Please create an enrolment first."
            )
            return

        if not obtained or not maximum:
            QMessageBox.warning(
                self, "Warning", "Please enter both marks."
            )
            return

        try:
            float(obtained)
            float(maximum)
        except ValueError:
            QMessageBox.warning(
                self, "Invalid Input", "Please enter valid numbers."
            )
            return

        success, message = add_result(
            enrolment_id, obtained, maximum
        )

        if success:
            QMessageBox.information(self, "Success", message)
            self.clear_fields()
            self.load_results()
            self.load_enrolments()
        else:
            QMessageBox.warning(self, "Error", message)

    # Select result from table
    def select_result(self, row, column):

        self.selected_marks_id = int(
            self.table.item(row, 0).text()
        )

        self.obtained_input.setText(
            self.table.item(row, 6).text()
        )

        self.maximum_input.setText(
            self.table.item(row, 7).text()
        )

        enrolment_id = int(
            self.table.item(row, 1).text()
        )

        index = self.enrolment_combo.findData(enrolment_id)

        if index >= 0:
            self.enrolment_combo.setCurrentIndex(index)

    # Update result
    def update_result_record(self):

        if self.selected_marks_id is None:
            QMessageBox.warning(
                self, "Warning", "Please select a result from the table."
            )
            return

        obtained = self.obtained_input.text().strip()
        maximum = self.maximum_input.text().strip()

        if not obtained or not maximum:
            QMessageBox.warning(
                self, "Warning", "Please enter both marks."
            )
            return

        try:
            float(obtained)
            float(maximum)
        except ValueError:
            QMessageBox.warning(
                self, "Invalid Input", "Please enter valid numbers."
            )
            return

        success, message = update_result(
            self.selected_marks_id, obtained, maximum
        )

        if success:
            QMessageBox.information(self, "Success", message)
            self.clear_fields()
            self.load_results()
        else:
            QMessageBox.warning(self, "Error", message)

    # Delete result
    def delete_result_record(self):

        if self.selected_marks_id is None:
            QMessageBox.warning(
                self, "Warning", "Please select a result from the table."
            )
            return

        answer = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this result?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            success, message = delete_result(
                self.selected_marks_id
            )

            if success:
                QMessageBox.information(self, "Success", message)
                self.clear_fields()
                self.load_results()
            else:
                QMessageBox.warning(self, "Error", message)

    # Load all results into table
    def load_results(self):

        records = get_all_results()

        self.table.setRowCount(0)

        for row_data in records:

            row_number = self.table.rowCount()
            self.table.insertRow(row_number)

            for column_number, value in enumerate(row_data):

                item = QTableWidgetItem(str(value))

                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(
                    row_number, column_number, item
                )

    # Clear input fields
    def clear_fields(self):

        self.obtained_input.clear()
        self.maximum_input.clear()

        self.selected_marks_id = None

        self.table.clearSelection()

        self.enrolment_combo.setCurrentIndex(0)

    # Refresh data
    def refresh_data(self):

        self.load_enrolments()
        self.load_results()
        self.clear_fields()
