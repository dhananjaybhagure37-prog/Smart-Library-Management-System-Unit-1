"""Automated test suite for Smart Library Management System - Unit 1."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import library_system


class TestSmartLibraryUnit1(unittest.TestCase):
    """Verify all Unit 1 core functions, validations, and CLI flows."""

    def setUp(self):
        """Reset global library list before each test."""
        library_system.library.clear()
        self.books = []

    def test_01_add_valid_book(self):
        ok, msg = library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", "3"
        )
        self.assertTrue(ok)
        self.assertIn("added successfully", msg)
        self.assertEqual(len(self.books), 1)
        self.assertEqual(self.books[0]["total_copies"], 3)
        self.assertEqual(self.books[0]["available_copies"], 3)

    def test_02_reject_duplicate_book_id_case_insensitive(self):
        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", "3"
        )
        ok_exact, msg_exact = library_system.add_book_record(
            self.books, "B101", "Duplicate", "Author", "2"
        )
        ok_lower, msg_lower = library_system.add_book_record(
            self.books, "b101", "Duplicate Lower", "Author", "2"
        )
        self.assertFalse(ok_exact)
        self.assertFalse(ok_lower)
        self.assertIn("already exists", msg_exact)
        self.assertIn("already exists", msg_lower)
        self.assertEqual(len(self.books), 1)

    def test_03_reject_non_numeric_copies(self):
        ok, msg = library_system.add_book_record(
            self.books, "B102", "Algorithms", "A. Sen", "abc"
        )
        self.assertFalse(ok)
        self.assertIn("valid whole number", msg)
        self.assertEqual(len(self.books), 0)

    def test_04_reject_zero_negative_and_empty_fields(self):
        invalid_cases = [
            ("", "Title", "Author", "2"),
            ("B103", "   ", "Author", "2"),
            ("B104", "Title", "", "2"),
            ("B105", "Title", "Author", "0"),
            ("B106", "Title", "Author", "-4"),
            ("B107", "Title", "Author", True),
        ]
        for book_id, title, author, copies in invalid_cases:
            with self.subTest(book_id=book_id, copies=copies):
                ok, _ = library_system.add_book_record(
                    self.books, book_id, title, author, copies
                )
                self.assertFalse(ok)
        self.assertEqual(len(self.books), 0)

    def test_05_display_books_empty_and_populated(self):
        empty_output = library_system.format_books_table(self.books)
        self.assertEqual(empty_output, "No books available in the library.")

        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", 3
        )
        table = library_system.format_books_table(self.books)
        self.assertIn("B101", table)
        self.assertIn("Python Programming", table)
        self.assertIn("R. Nair", table)
        self.assertIn("Total", table)
        self.assertIn("Available", table)

    def test_06_search_existing_by_id_and_title(self):
        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", 3
        )
        library_system.add_book_record(
            self.books, "B102", "Computational Thinking", "J. Wing", 2
        )

        by_title = library_system.search_books_by_keyword(self.books, "python")
        by_id = library_system.search_books_by_keyword(self.books, "b102")
        self.assertEqual(len(by_title), 1)
        self.assertEqual(by_title[0]["book_id"], "B101")
        self.assertEqual(len(by_id), 1)
        self.assertEqual(by_id[0]["title"], "Computational Thinking")

    def test_07_search_non_existing_and_empty_keyword(self):
        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", 3
        )
        self.assertEqual(
            library_system.search_books_by_keyword(self.books, "Chemistry"), []
        )
        self.assertEqual(
            library_system.search_books_by_keyword(self.books, "   "), []
        )

    def test_08_issue_available_book(self):
        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", 3
        )
        ok, msg = library_system.issue_book_by_id(self.books, "B101")
        self.assertTrue(ok)
        self.assertIn("Available copies now: 2", msg)
        self.assertEqual(self.books[0]["available_copies"], 2)

    def test_09_issue_out_of_stock_and_missing_id(self):
        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", 1
        )
        ok_first, _ = library_system.issue_book_by_id(self.books, "B101")
        ok_second, msg_second = library_system.issue_book_by_id(self.books, "B101")
        ok_missing, msg_missing = library_system.issue_book_by_id(self.books, "B999")

        self.assertTrue(ok_first)
        self.assertFalse(ok_second)
        self.assertIn("out of stock", msg_second.lower())
        self.assertEqual(self.books[0]["available_copies"], 0)
        self.assertFalse(ok_missing)
        self.assertIn("not found", msg_missing.lower())

    def test_10_return_book_updates_availability(self):
        library_system.add_book_record(
            self.books, "B101", "Python Programming", "R. Nair", 2
        )
        library_system.issue_book_by_id(self.books, "B101")
        ok, msg = library_system.return_book_by_id(self.books, "b101")
        self.assertTrue(ok)
        self.assertIn("Available copies now: 2", msg)
        self.assertEqual(self.books[0]["available_copies"], 2)

    def test_11_return_when_all_copies_present_and_missing_id(self):
        library_system.add_book_record(
            self.books, "B102", "Computational Thinking", "J. Wing", 2
        )
        ok_full, msg_full = library_system.return_book_by_id(self.books, "B102")
        ok_missing, msg_missing = library_system.return_book_by_id(self.books, "B999")

        self.assertFalse(ok_full)
        self.assertIn("already in the library", msg_full.lower())
        self.assertFalse(ok_missing)
        self.assertIn("not found", msg_missing.lower())

    def test_12_interactive_menu_full_workflow(self):
        inputs = [
            "9",  # Invalid menu option
            "1", "B101", "Python Programming", "R. Nair", "3",  # Add book
            "2",  # Display all books
            "3", "Python",  # Search existing
            "3", "Chemistry",  # Search missing
            "4", "B101",  # Issue book
            "5", "B101",  # Return book
            "6",  # Exit
        ]
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(buffer):
            library_system.main()

        output = buffer.getvalue()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", output)
        self.assertIn("Book 'Python Programming' added successfully.", output)
        self.assertIn("No matching book found.", output)
        self.assertIn("Available copies now: 2.", output)
        self.assertIn("Available copies now: 3.", output)
        self.assertIn("Thank you for using the Smart Library Management System. Goodbye!", output)

    def test_13_eof_graceful_exit(self):
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=EOFError), redirect_stdout(buffer):
            library_system.main()
        self.assertIn("Goodbye!", buffer.getvalue())

    def test_14_run_demo_executes_cleanly(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            library_system.run_demo()
        output = buffer.getvalue()
        self.assertIn("DRY RUN DEMO", output)
        self.assertIn("Python Programming", output)
        self.assertIn("out of stock", output)


if __name__ == "__main__":
    unittest.main()
