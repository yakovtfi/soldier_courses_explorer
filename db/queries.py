def search_by_institution(conn, keyword):
    sql = """
    SELECT institution, city, course, district, telephone, email
    FROM courses__1_
    WHERE institution LIKE CONCAT('%', %s, '%')
    LIMIT 50
    """
    cursor = conn.cursor()
    cursor.execute(sql, (keyword,))
    results = cursor.fetchall()
    cursor.close()
    return results


def search_by_course(conn, keyword):
    sql = """
    SELECT institution, city, course, district, telephone, email
    FROM courses__1_
    WHERE course LIKE CONCAT('%', %s, '%')
    LIMIT 50
    """
    cursor = conn.cursor()
    cursor.execute(sql, (keyword,))
    results = cursor.fetchall()
    cursor.close()
    return results


def get_most_common_course(conn):
    sql = """
    SELECT course, COUNT(*) AS num
    FROM courses__1_
    GROUP BY course
    ORDER BY num DESC
    LIMIT 1
    """
    cursor = conn.cursor()
    cursor.execute(sql)
    result = cursor.fetchone()
    cursor.close()
    return result


def get_least_common_course(conn):
    sql = """
    SELECT course, COUNT(*) AS num
    FROM courses__1_
    GROUP BY course
    ORDER BY num ASC
    LIMIT 1
    """
    cursor = conn.cursor()
    cursor.execute(sql)
    result = cursor.fetchone()
    cursor.close()
    return result


def get_top_5_courses(conn):
    sql = """
    SELECT course, COUNT(*) AS num
    FROM courses__1_
    GROUP BY course
    ORDER BY num DESC
    LIMIT 5
    """
    cursor = conn.cursor()
    cursor.execute(sql)
    results = cursor.fetchall()
    cursor.close()
    return results


def get_course_count_per_district(conn):
    sql = """
    SELECT district, COUNT(*) AS num_courses
    FROM courses__1_
    GROUP BY district
    ORDER BY num_courses DESC
    """
    cursor = conn.cursor()
    cursor.execute(sql)
    results = cursor.fetchall()
    cursor.close()
    return results


def get_courses_by_district(conn, district_name):
    sql = """
    SELECT institution, city, course, telephone, email
    FROM courses__1_
    WHERE district = %s
    """
    cursor = conn.cursor()
    cursor.execute(sql, (district_name,))
    results = cursor.fetchall()
    cursor.close()
    return results


def run_free_query(conn, sql):
    if not sql.strip().upper().startswith("SELECT"):
        return None, "Error: Only SELECT queries are allowed!"

    cursor = conn.cursor()
    cursor.execute(sql)
    results = cursor.fetchall()
    column_names = [desc[0] for desc in cursor.description] if cursor.description else []
    cursor.close()
    return results, column_names
