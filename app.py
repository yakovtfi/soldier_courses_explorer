from db.connection import get_connection
from db.load_csv import load_csv_to_db
from db.queries import *


def print_menu():
    print("\n1. Load CSV into DB")
    print("2. Search records by institution name")
    print("3. Search records by course name")
    print("4. Find most/least common course")
    print("5. Show course count per district")
    print("6. Free SQL query")
    print("7. Exit")


def handle_load_csv():
    load_csv_to_db()


def handle_search_by_institution():
    keyword = input("Enter institution name: ")
    conn = get_connection()
    if not conn:
        return
    
    results = search_by_institution(conn, keyword)
    if results:
        for r in results:
            print(r)
    else:
        print("No records found.")
    conn.close()


def handle_search_by_course():
    keyword = input("Enter course name: ")
    conn = get_connection()
    if not conn:
        return
    
    results = search_by_course(conn, keyword)
    if results:
        for r in results:
            print(r)
    else:
        print("No records found.")
    conn.close()


def handle_most_least_common():
    conn = get_connection()
    if not conn:
        return
    
    most = get_most_common_course(conn)
    least = get_least_common_course(conn)
    
    if most:
        print(f"Most common: {most[0]} ({most[1]} times)")
    if least:
        print(f"Least common: {least[0]} ({least[1]} times)")
    
    conn.close()


def handle_course_count_per_district():
    conn = get_connection()
    if not conn:
        return
    
    results = get_course_count_per_district(conn)
    for district, count in results:
        print(f"{district}: {count}")
    
    conn.close()


def handle_free_query():
    sql = input("Enter SQL query: ")
    conn = get_connection()
    if not conn:
        return
    
    results, columns = run_free_query(conn, sql)
    if results is None:
        print(columns)
    else:
        for r in results:
            print(r)
    
    conn.close()


def main():
    while True:
        print_menu()
        choice = input("\nChoose option (1-7): ")
        
        if choice == '1':
            handle_load_csv()
        elif choice == '2':
            handle_search_by_institution()
        elif choice == '3':
            handle_search_by_course()
        elif choice == '4':
            handle_most_least_common()
        elif choice == '5':
            handle_course_count_per_district()
        elif choice == '6':
            handle_free_query()
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
