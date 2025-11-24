import csv
import os
from db.connection import get_connection


def load_csv_to_db():
    csv_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        'data',
        'courses.csv'
    )
    
    if not os.path.exists(csv_path):
        print(f"Error: CSV file not found at {csv_path}")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    
    with open(csv_path, 'r', encoding='utf-8') as file:
        csv_reader = csv.reader(file)
        next(csv_reader)
        count = 0
        
        sql = """
        INSERT INTO courses__1_ (
            institution, city, address, course,
            district, telephone, email
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        for row in csv_reader:
            if len(row) >= 7:
                cursor.execute(sql, (row[0], row[1], row[2], row[3], row[4], row[5], row[6]))
                count += 1
        
        conn.commit()
        print(f"Loaded {count} records")
    
    cursor.close()
    conn.close()
# def run_free_query(conn, sql):
#     if not sql.strip().upper().startswith("SELECT"):
#         return None, "Error: Only SELECT queries are allowed!"
#
#     cursor = conn.cursor()
#     cursor.execute(sql)
#     results = cursor.fetchall()
#     column_names = [desc[0] for desc in cursor.description] if cursor.description else []
#     cursor.close()
#     return results, column_names