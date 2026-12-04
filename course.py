
from database import get_connection


# Add a course
def add_course(course_code, course_name, duration, course_fee):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
        INSERT INTO courses
        (course_code, course_name, duration, course_fee)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (course_code, course_name, duration, course_fee)
        )

        connection.commit()

        return True, "Course added successfully!"

    except Exception as error:
        return False, str(error)

    finally:
        if cursor:
            cursor.close()
        connection.close()


# View all courses
def get_all_courses():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM courses ORDER BY course_id ASC")

        return cursor.fetchall()

    except Exception as error:
        print(error)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Search courses
def search_course(keyword):

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
        SELECT * FROM courses
        WHERE course_code LIKE %s
        OR course_name LIKE %s
        """

        value = "%" + keyword + "%"

        cursor.execute(sql, (value, value))

        return cursor.fetchall()

    except Exception as error:
        print(error)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Update course
def update_course(course_id, course_code, course_name,
                  duration, course_fee):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
        UPDATE courses
        SET course_code = %s,
            course_name = %s,
            duration = %s,
            course_fee = %s
        WHERE course_id = %s
        """

        cursor.execute(
            sql,
            (course_code, course_name, duration, course_fee, course_id)
        )

        connection.commit()

        return True, "Course updated successfully!"

    except Exception as error:
        return False, str(error)

    finally:
        if cursor:
            cursor.close()
        connection.close()


# Delete course
def delete_course(course_id):

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed!"

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM courses WHERE course_id = %s",
            (course_id,)
        )

        connection.commit()

        return True, "Course deleted successfully!"

    except Exception as error:
        return False, "Cannot delete this course because it may have enrolments.\n" + str(error)

    finally:
        if cursor:
            cursor.close()
        connection.close()
