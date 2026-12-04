
import csv
import os

from database import get_connection


# 1. Get complete student report
def get_student_report():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                s.student_id,
                s.student_code,
                s.student_name,
                s.email,
                s.phone,
                COUNT(DISTINCT e.enrolment_id) AS total_courses,
                ROUND(AVG(
                    CASE
                        WHEN m.maximum_marks > 0
                        THEN (m.marks_obtained / m.maximum_marks) * 100
                    END
                ), 2) AS average_percentage
            FROM students s
            LEFT JOIN enrolments e
                ON s.student_id = e.student_id
            LEFT JOIN marks m
                ON e.enrolment_id = m.enrolment_id
            GROUP BY
                s.student_id,
                s.student_code,
                s.student_name,
                s.email,
                s.phone
            ORDER BY s.student_id
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Student report error:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 2. Get complete course report
def get_course_report():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.duration,
                c.course_fee,
                COUNT(DISTINCT e.student_id) AS total_students,
                ROUND(AVG(
                    CASE
                        WHEN m.maximum_marks > 0
                        THEN (m.marks_obtained / m.maximum_marks) * 100
                    END
                ), 2) AS average_percentage
            FROM courses c
            LEFT JOIN enrolments e
                ON c.course_id = e.course_id
            LEFT JOIN marks m
                ON e.enrolment_id = m.enrolment_id
            GROUP BY
                c.course_id,
                c.course_code,
                c.course_name,
                c.duration,
                c.course_fee
            ORDER BY c.course_id
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Course report error:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 3. Get student performance report
def get_performance_report():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                s.student_code,
                s.student_name,
                c.course_code,
                c.course_name,
                m.marks_obtained,
                m.maximum_marks,
                ROUND(
                    (m.marks_obtained / m.maximum_marks) * 100,
                    2
                ) AS percentage
            FROM marks m
            JOIN enrolments e
                ON m.enrolment_id = e.enrolment_id
            JOIN students s
                ON e.student_id = s.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            WHERE m.maximum_marks > 0
            ORDER BY percentage DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Performance report error:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 4. Get top-performing students
def get_top_performers():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                s.student_code,
                s.student_name,
                ROUND(
                    AVG(
                        (m.marks_obtained / m.maximum_marks) * 100
                    ), 2
                ) AS average_percentage
            FROM students s
            JOIN enrolments e
                ON s.student_id = e.student_id
            JOIN marks m
                ON e.enrolment_id = m.enrolment_id
            WHERE m.maximum_marks > 0
            GROUP BY
                s.student_id,
                s.student_code,
                s.student_name
            ORDER BY average_percentage DESC
            LIMIT 10
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Top performers error:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 5. Get dashboard statistics
def get_dashboard_statistics():

    connection = get_connection()

    if connection is None:
        return {
            "total_students": 0,
            "total_courses": 0,
            "total_enrolments": 0,
            "total_results": 0
        }

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM students")
        total_students = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM courses")
        total_courses = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM enrolments")
        total_enrolments = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM marks")
        total_results = cursor.fetchone()[0]

        return {
            "total_students": total_students,
            "total_courses": total_courses,
            "total_enrolments": total_enrolments,
            "total_results": total_results
        }

    except Exception as e:
        print("Dashboard statistics error:", e)
        return {
            "total_students": 0,
            "total_courses": 0,
            "total_enrolments": 0,
            "total_results": 0
        }

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 6. Export report to CSV
def export_to_csv(records, headers, filename):

    if not records:
        return False, "No records available to export."

    try:
        export_folder = "exports"

        os.makedirs(export_folder, exist_ok=True)

        file_path = os.path.join(export_folder, filename)

        with open(
            file_path,
            mode="w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.writer(file)

            writer.writerow(headers)
            writer.writerows(records)

        return True, f"Report exported successfully: {file_path}"

    except Exception as e:
        return False, str(e)
