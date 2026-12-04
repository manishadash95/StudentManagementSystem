
from database import get_connection


# Add a new student
def add_student(student_code, student_name, dob, gender, email, phone):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    try:
        cursor = connection.cursor()

        sql = """
        INSERT INTO students
        (student_code, student_name, date_of_birth, gender, email, phone)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (student_code, student_name, dob, gender, email, phone)

        cursor.execute(sql, values)
        connection.commit()

        return True, "Student added successfully!"

    except Exception as error:
        return False, str(error)

    finally:
        cursor.close()
        connection.close()


# Display all students
def get_all_students():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM students ORDER BY student_id ASC")

        students = cursor.fetchall()

        return students

    except Exception as error:
        print("Error:", error)
        return []

    finally:
        cursor.close()
        connection.close()


# Search students
def search_student(keyword):

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        sql = """
        SELECT * FROM students
        WHERE student_code LIKE %s
        OR student_name LIKE %s
        """

        value = "%" + keyword + "%"

        cursor.execute(sql, (value, value))

        return cursor.fetchall()

    except Exception as error:
        print("Error:", error)
        return []

    finally:
        cursor.close()
        connection.close()


# Update student information
def update_student(student_id, student_code, student_name,
                   dob, gender, email, phone):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    try:
        cursor = connection.cursor()

        sql = """
        UPDATE students
        SET student_code = %s,
            student_name = %s,
            date_of_birth = %s,
            gender = %s,
            email = %s,
            phone = %s
        WHERE student_id = %s
        """

        values = (
            student_code,
            student_name,
            dob,
            gender,
            email,
            phone,
            student_id
        )

        cursor.execute(sql, values)
        connection.commit()

        return True, "Student updated successfully!"

    except Exception as error:
        return False, str(error)

    finally:
        cursor.close()
        connection.close()


# Delete a student
def delete_student(student_id):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        return True, "Student deleted successfully!"

    except Exception as error:
        return False, "Cannot delete this student. They may have enrolments.\n" + str(error)

    finally:
        cursor.close()
        connection.close()
