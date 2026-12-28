import sqlite3
import unittest
import student_manager as app


class StudentTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        app.create_table(self.db)

    def test_empty_directory(self):
        self.assertEqual(app.view_students(self.db), [])

    def test_add(self):
        key = app.add_student(self.db, " O'Neil ", "IT", 2)
        self.assertEqual(app.view_students(self.db), [(key, "O'Neil", "IT", 2)])

    def test_search(self):
        app.add_student(self.db, "María", "Computer Science", 2)
        app.add_student(self.db, "Alex", "History", 1)
        for term in ("RÍA", "science"):
            self.assertEqual([r[1] for r in app.search_students(self.db, term)], ["María"])

    def test_invalid_inputs(self):
        for values in [("", "IT", 1), ("Sam", " ", 1), ("Sam", "IT", 0), ("Sam", "IT", 11)]:
            with self.assertRaises(ValueError):
                app.add_student(self.db, *values)
        self.assertEqual(app.view_students(self.db), [])

    def test_no_match(self):
        app.add_student(self.db, "Sam", "IT", 1)
        self.assertEqual(app.search_students(self.db, "%"), [])
