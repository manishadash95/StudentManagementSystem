
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QTableWidget, QTableWidgetItem,
    QComboBox, QMessageBox, QFileDialog,
    QHeaderView
)
from PyQt5.QtCore import Qt

from reports import (
    get_student_report,
    get_course_report,
    get_performance_report,
    get_top_performers,
    export_to_csv
)


class ReportsForm(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Reports and Analytics")
        self.setMinimumSize(1100, 650)

        self.current_records = []
        self.current_headers = []
        self.current_report_name = ""

        self.create_ui()

    def create_ui(self):

        main_layout = QVBoxLayout()

        heading = QLabel("Reports and Analytics")
        heading.setAlignment(Qt.AlignCenter)
        heading.setStyleSheet(
            "font-size: 24px; font-weight: bold; padding: 10px;"
        )

        main_layout.addWidget(heading)

        selection_layout = QHBoxLayout()

        self.report_combo = QComboBox()

        self.report_combo.addItems([
            "Select Report",
            "Student Report",
            "Course Report",
            "Performance Report",
            "Top 10 Performers"
        ])

        self.show_button = QPushButton("Show Report")
        self.export_button = QPushButton("Export CSV")
        self.refresh_button = QPushButton("Refresh")

        selection_layout.addWidget(QLabel("Choose Report:"))
        selection_layout.addWidget(self.report_combo)
        selection_layout.addWidget(self.show_button)
        selection_layout.addWidget(self.export_button)
        selection_layout.addWidget(self.refresh_button)

        main_layout.addLayout(selection_layout)

        self.table = QTableWidget()

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeToContents
        )

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

        self.show_button.clicked.connect(self.show_report)
        self.export_button.clicked.connect(self.export_report)
        self.refresh_button.clicked.connect(self.show_report)

    def show_report(self):

        report_name = self.report_combo.currentText()

        if report_name == "Select Report":
            QMessageBox.warning(
                self, "Warning", "Please select a report."
            )
            return

        if report_name == "Student Report":
            records = get_student_report()
            headers = [
                "Student ID", "Student Code", "Student Name",
                "Email", "Phone", "Total Courses",
                "Average Percentage"
            ]

        elif report_name == "Course Report":
            records = get_course_report()
            headers = [
                "Course ID", "Course Code", "Course Name",
                "Duration", "Course Fee", "Total Students",
                "Average Percentage"
            ]

        elif report_name == "Performance Report":
            records = get_performance_report()
            headers = [
                "Student Code", "Student Name", "Course Code",
                "Course Name", "Obtained Marks",
                "Maximum Marks", "Percentage"
            ]

        elif report_name == "Top 10 Performers":
            records = get_top_performers()
            headers = [
                "Student Code", "Student Name",
                "Average Percentage"
            ]

        else:
            return

        self.current_records = records
        self.current_headers = headers
        self.current_report_name = report_name

        self.table.clear()
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        self.table.setRowCount(len(records))

        for row_number, row_data in enumerate(records):
            for column_number, value in enumerate(row_data):

                if value is None:
                    value = "Not Available"

                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(
                    row_number, column_number, item
                )

        if not records:
            QMessageBox.information(
                self, "No Records",
                "No records found for this report."
            )

    def export_report(self):

        if not self.current_records:
            QMessageBox.warning(
                self, "Warning",
                "Please display a report before exporting."
            )
            return

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Save CSV Report",
            self.current_report_name.replace(" ", "_") + ".csv",
            "CSV Files (*.csv)"
        )

        if not filename:
            return

        if not filename.lower().endswith(".csv"):
            filename += ".csv"

        success, message = export_to_csv(
            self.current_records,
            self.current_headers,
            filename
        )

        if success:
            QMessageBox.information(
                self, "Export Successful", message
            )
        else:
            QMessageBox.warning(
                self, "Export Error", message
            )
