
from database import get_connection


# 1. Get students and courses for the Results dropdown
def get_enrolments_for_results():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                e.enrolment_id,
                s.student_code,
                s.student_name,
                c.course_code,
                c.course_name
            FROM enrolments e
            JOIN students s
                ON e.student_id = s.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            ORDER BY e.enrolment_id
        """

        cursor.execute(query)
        records = cursor.fetchall()

        return records

    except Exception as e:
        print("Error getting enrolments:", e)
        return []

    finally:
        cursor.close()
        connection.close()


# 2. Calculate percentage
def calculate_percentage(marks_obtained, maximum_marks):

    if maximum_marks <= 0:
        raise ValueError("Maximum marks must be greater than 0.")

    percentage = (marks_obtained / maximum_marks) * 100

    return round(percentage, 2)


# 3. Calculate grade
def get_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 50:
        return "D"

    else:
        return "F"


# 4. Add student result
def add_result(enrolment_id, marks_obtained, maximum_marks):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    try:

        marks_obtained = float(marks_obtained)
        maximum_marks = float(maximum_marks)

        if maximum_marks <= 0:
            return False, "Maximum marks must be greater than 0."

        if marks_obtained < 0:
            return False, "Obtained marks cannot be negative."

        if marks_obtained > maximum_marks:
            return False, "Obtained marks cannot exceed maximum marks."

        cursor = connection.cursor()

        query = """
            INSERT INTO marks
            (enrolment_id, marks_obtained, maximum_marks)
            VALUES (%s, %s, %s)
        """

        values = (
            enrolment_id,
            marks_obtained,
            maximum_marks
        )

        cursor.execute(query, values)
        connection.commit()

        return True, "Student result added successfully."

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()


# 5. Get all student results
def get_all_results():

    connection = get_connection()

    if connection is None:
        return []

    try:

        cursor = connection.cursor()

        query = """
            SELECT
                m.marks_id,
                e.enrolment_id,
                s.student_code,
                s.student_name,
                c.course_code,
                c.course_name,
                m.marks_obtained,
                m.maximum_marks
            FROM marks m
            JOIN enrolments e
                ON m.enrolment_id = e.enrolment_id
            JOIN students s
                ON e.student_id = s.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            ORDER BY m.marks_id
        """

        cursor.execute(query)
        records = cursor.fetchall()

        results = []

        for row in records:

            marks_id = row[0]
            enrolment_id = row[1]
            student_code = row[2]
            student_name = row[3]
            course_code = row[4]
            course_name = row[5]
            marks_obtained = float(row[6])
            maximum_marks = float(row[7])

            percentage = calculate_percentage(
                marks_obtained,
                maximum_marks
            )

            grade = get_grade(percentage)

            results.append((
                marks_id,
                enrolment_id,
                student_code,
                student_name,
                course_code,
                course_name,
                marks_obtained,
                maximum_marks,
                percentage,
                grade
            ))

        return results

    except Exception as e:
        print("Error getting results:", e)
        return []

    finally:
        cursor.close()
        connection.close()


# 6. Update student result
def update_result(marks_id, marks_obtained, maximum_marks):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    try:

        marks_obtained = float(marks_obtained)
        maximum_marks = float(maximum_marks)

        if maximum_marks <= 0:
            return False, "Maximum marks must be greater than 0."

        if marks_obtained < 0:
            return False, "Obtained marks cannot be negative."

        if marks_obtained > maximum_marks:
            return False, "Obtained marks cannot exceed maximum marks."

        cursor = connection.cursor()

        query = """
            UPDATE marks
            SET marks_obtained = %s,
                maximum_marks = %s
            WHERE marks_id = %s
        """

        values = (
            marks_obtained,
            maximum_marks,
            marks_id
        )

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount == 0:
            return False, "Result not found."

        return True, "Student result updated successfully."

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()


# 7. Delete student result
def delete_result(marks_id):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    try:

        cursor = connection.cursor()

        query = """
            DELETE FROM marks
            WHERE marks_id = %s
        """

        cursor.execute(query, (marks_id,))
        connection.commit()

        if cursor.rowcount == 0:
            return False, "Result not found."

        return True, "Student result deleted successfully."

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        cursor.close()
        connection.close()
