"""A terminal-based student directory. Use fictional records for practice."""
from contextlib import closing
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).with_name("students.db")


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            major TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)


def add_student(conn, name, major, year):
    name, major = name.strip(), major.strip()
    if not name or not major:
        raise ValueError("Name and major are required.")
    if not isinstance(year, int) or not 1 <= year <= 10:
        raise ValueError("Year of study must be between 1 and 10.")
    with conn:
        result = conn.execute(
            "INSERT INTO students (name, major, year) VALUES (?, ?, ?)",
            (name, major, year),
        )
    return result.lastrowid


def view_students(conn):
    return conn.execute("SELECT id, name, major, year FROM students ORDER BY id").fetchall()


def search_students(conn, term):
    """Look for a literal substring in the name or major."""
    term = term.strip().casefold()
    if not term:
        raise ValueError("Enter a name or major.")
    return [row for row in view_students(conn)
            if term in row[1].casefold() or term in row[2].casefold()]


def display(rows):
    if not rows:
        print("No students found.")
    for student_id, name, major, year in rows:
        print(f"ID: {student_id} | Name: {name} | Major: {major} | Year: {year}")


def menu(conn):
    create_table(conn)
    while True:
        print("\nStudent Manager\n1. Add student\n2. View students\n3. Search\n4. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                name = input("Name: ")
                major = input("Major: ")
                year = input("Year of study (1-10): ").strip()
                if not year.isdecimal() or len(year) > 2:
                    raise ValueError("Enter a whole number between 1 and 10.")
                student_id = add_student(conn, name, major, int(year))
                print(f"Student added with ID {student_id}.")
            elif choice == "2":
                display(view_students(conn))
            elif choice == "3":
                display(search_students(conn, input("Name or major: ")))
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Choose an option from 1 to 4.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    with closing(sqlite3.connect(DB_PATH)) as database:
        menu(database)
