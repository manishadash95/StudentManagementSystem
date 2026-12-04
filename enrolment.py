
from database import get_connection


# Get all students for the enrolment screen
def get_students_for_enrolment():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT student_id, student_code, student_name
            FROM students
            ORDER BY student_name
        """)

        return cursor.fetchall()

    except Exception as error:
        print("Student loading error:", error)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Get all courses for the enrolment screen
def get_courses_for_enrolment():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT course_id, course_code, course_name
            FROM courses
            ORDER BY course_name
        """)

        return cursor.fetchall()

    except Exception as error:
        print("Course loading error:", error)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Add a new enrolment
def add_enrolment(student_id, course_id, enrolment_date):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO enrolments
            (student_id, course_id, enrolment_date)
            VALUES (%s, %s, %s)
        """

        values = (student_id, course_id, enrolment_date)

        cursor.execute(sql, values)

        connection.commit()

        return True, "Student enrolled successfully!"

    except Exception as error:
        return False, str(error)

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Display all enrolments
def get_all_enrolments():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            SELECT
                e.enrolment_id,
                s.student_code,
                s.student_name,
                c.course_code,
                c.course_name,
                e.enrolment_date
            FROM enrolments e
            JOIN students s
                ON e.student_id = s.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            ORDER BY e.enrolment_id DESC
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Exception as error:
        print("Enrolment loading error:", error)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Delete an enrolment
def delete_enrolment(enrolment_id):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM enrolments WHERE enrolment_id = %s",
            (enrolment_id,)
        )

        connection.commit()

        return True, "Enrolment deleted successfully!"

    except Exception as error:
        return False, str(error)

    finally:
        if cursor:
            cursor.close()
        connection.close()
