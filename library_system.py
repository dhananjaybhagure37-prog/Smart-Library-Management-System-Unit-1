"""
Smart Library Management System - Unit 1
Python Programming - Unit 1: Computational Thinking and Basic Program Development

A beginner-friendly, console-based, menu-driven Python application that allows a
librarian to manage book records using Python fundamentals (variables, data types,
conditions, loops, functions, lists, and dictionaries).

Menu Operations:
    1. Add a New Book
    2. Display All Books
    3. Search Book by ID or Title
    4. Issue a Book
    5. Return a Book
    6. Exit
"""

import sys

# Global in-memory list to store all book records.
# Each book is stored as a dictionary with keys:
#   "book_id", "title", "author", "total_copies", "available_copies"
library = []


def find_book_by_id(book_list, book_id):
    """Return the matching book dictionary for a Book ID (case-insensitive), or None."""
    target_id = book_id.strip().lower()
    if not target_id:
        return None

    for book in book_list:
        if book["book_id"].strip().lower() == target_id:
            return book
    return None


def parse_positive_copies(raw_copies):
    """Parse and validate that the copy count is a positive whole number."""
    if isinstance(raw_copies, bool):
        return None, "Error: Please enter a valid whole number for copies."

    if isinstance(raw_copies, int):
        copies = raw_copies
    else:
        try:
            copies = int(str(raw_copies).strip())
        except ValueError:
            return None, "Error: Please enter a valid whole number for copies."

    if copies <= 0:
        return None, "Error: Number of copies must be a positive integer."

    return copies, ""


def _fit_text(text, width):
    """Shorten text cleanly with '...' when it exceeds a table column width."""
    if len(text) <= width:
        return text
    return text[: width - 3] + "..."


def format_books_table(book_list):
    """Format a list of book dictionaries as an aligned text table."""
    if not book_list:
        return "No books available in the library."

    header = f"{'ID':<10}{'Title':<28}{'Author':<22}{'Total':<8}{'Available':<10}"
    divider = "-" * 78
    lines = [header, divider]

    for book in book_list:
        row = (
            f"{_fit_text(book['book_id'], 9):<10}"
            f"{_fit_text(book['title'], 27):<28}"
            f"{_fit_text(book['author'], 21):<22}"
            f"{book['total_copies']:<8}"
            f"{book['available_copies']:<10}"
        )
        lines.append(row)

    return "\n".join(lines)


def add_book_record(book_list, book_id, title, author, raw_copies):
    """Validate inputs and add a new book dictionary to book_list."""
    clean_id = book_id.strip()
    clean_title = title.strip()
    clean_author = author.strip()

    if not clean_id:
        return False, "Error: Book ID cannot be empty."

    if find_book_by_id(book_list, clean_id) is not None:
        return False, f"Error: A book with ID '{clean_id}' already exists."

    if not clean_title:
        return False, "Error: Book Title cannot be empty."

    if not clean_author:
        return False, "Error: Author Name cannot be empty."

    total_copies, error_message = parse_positive_copies(raw_copies)
    if total_copies is None:
        return False, error_message

    new_book = {
        "book_id": clean_id,
        "title": clean_title,
        "author": clean_author,
        "total_copies": total_copies,
        "available_copies": total_copies,
    }
    book_list.append(new_book)
    return True, f"Book '{clean_title}' added successfully."


def search_books_by_keyword(book_list, keyword):
    """Search book_list by exact Book ID or partial Title (case-insensitive)."""
    query = keyword.strip().lower()
    if not query:
        return []

    matches = []
    for book in book_list:
        id_match = query == book["book_id"].strip().lower()
        title_match = query in book["title"].lower()
        if id_match or title_match:
            matches.append(book)
    return matches


def issue_book_by_id(book_list, book_id):
    """Issue one copy of a book if at least one copy is available."""
    clean_id = book_id.strip()
    if not clean_id:
        return False, "Error: Book ID cannot be empty."

    book = find_book_by_id(book_list, clean_id)
    if book is None:
        return False, f"Error: Book ID '{clean_id}' not found."

    if book["available_copies"] > 0:
        book["available_copies"] -= 1
        return (
            True,
            f"Book '{book['title']}' issued successfully. "
            f"Available copies now: {book['available_copies']}.",
        )

    return False, f"Sorry, '{book['title']}' is currently out of stock."


def return_book_by_id(book_list, book_id):
    """Accept a returned copy of a book if any copy is currently issued out."""
    clean_id = book_id.strip()
    if not clean_id:
        return False, "Error: Book ID cannot be empty."

    book = find_book_by_id(book_list, clean_id)
    if book is None:
        return False, f"Error: Book ID '{clean_id}' not found."

    if book["available_copies"] < book["total_copies"]:
        book["available_copies"] += 1
        return (
            True,
            f"Book '{book['title']}' returned successfully. "
            f"Available copies now: {book['available_copies']}.",
        )

    return False, "Error: All copies of this book are already in the library."


def add_book(book_list=None):
    """Interactive prompt to add a new book to the library."""
    target_library = library if book_list is None else book_list
    print("\n--- Add a New Book ---")

    book_id = input("Enter Book ID: ").strip()
    if not book_id:
        print("Error: Book ID cannot be empty.")
        return

    if find_book_by_id(target_library, book_id) is not None:
        print(f"Error: A book with ID '{book_id}' already exists.")
        return

    title = input("Enter Book Title: ").strip()
    if not title:
        print("Error: Book Title cannot be empty.")
        return

    author = input("Enter Author Name: ").strip()
    if not author:
        print("Error: Author Name cannot be empty.")
        return

    raw_copies = input("Enter Total Number of Copies: ").strip()
    _, message = add_book_record(target_library, book_id, title, author, raw_copies)
    print(message)


def display_books(book_list=None):
    """Display all books currently stored in the library."""
    target_library = library if book_list is None else book_list
    print("\n--- Library Book List ---")
    print(format_books_table(target_library))


def search_book(book_list=None):
    """Interactive prompt to search for a book by ID or Title."""
    target_library = library if book_list is None else book_list
    print("\n--- Search Book by ID or Title ---")

    keyword = input("Enter Book ID or Title to search: ").strip()
    if not keyword:
        print("Error: Search keyword cannot be empty.")
        return

    results = search_books_by_keyword(target_library, keyword)
    if results:
        print(format_books_table(results))
    else:
        print("No matching book found.")


def issue_book(book_list=None):
    """Interactive prompt to issue a book to a student."""
    target_library = library if book_list is None else book_list
    print("\n--- Issue a Book ---")
    book_id = input("Enter Book ID to issue: ").strip()
    _, message = issue_book_by_id(target_library, book_id)
    print(message)


def return_book(book_list=None):
    """Interactive prompt to return an issued book back to the library."""
    target_library = library if book_list is None else book_list
    print("\n--- Return a Book ---")
    book_id = input("Enter Book ID to return: ").strip()
    _, message = return_book_by_id(target_library, book_id)
    print(message)


def display_menu():
    """Display the main menu options."""
    print("\n===== SMART LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a New Book")
    print("2. Display All Books")
    print("3. Search Book by ID or Title")
    print("4. Issue a Book")
    print("5. Return a Book")
    print("6. Exit")


def run_demo():
    """Run a non-interactive demonstration covering all Unit 1 features and checks."""
    demo_library = []
    print("===== SMART LIBRARY MANAGEMENT SYSTEM (DRY RUN DEMO) =====")

    print("\n[1] Adding books...")
    for book_id, title, author, copies in [
        ("B101", "Python Programming", "R. Nair", "3"),
        ("B102", "Computational Thinking", "J. Wing", "1"),
        ("B103", "Clean Problem Solving", "A. Kulkarni", "2"),
    ]:
        _, msg = add_book_record(demo_library, book_id, title, author, copies)
        print(msg)

    print("\n[2] Testing validation (duplicate ID and invalid copies)...")
    _, msg_dup = add_book_record(demo_library, "B101", "Duplicate", "Test", "2")
    print(msg_dup)
    _, msg_bad = add_book_record(demo_library, "B104", "Bad Copies", "Test", "abc")
    print(msg_bad)

    print("\n[3] Displaying all books...")
    print(format_books_table(demo_library))

    print("\n[4] Searching by Title ('Python') and by ID ('B102')...")
    print(format_books_table(search_books_by_keyword(demo_library, "Python")))
    print()
    print(format_books_table(search_books_by_keyword(demo_library, "B102")))

    print("\n[5] Issuing books (normal and out-of-stock check)...")
    print(issue_book_by_id(demo_library, "B101")[1])
    print(issue_book_by_id(demo_library, "B102")[1])
    print(issue_book_by_id(demo_library, "B102")[1])

    print("\n[6] Returning books (normal and all-copies-present check)...")
    print(return_book_by_id(demo_library, "B101")[1])
    print(return_book_by_id(demo_library, "B103")[1])

    print("\n[7] Final library state:")
    print(format_books_table(demo_library))


def main():
    """Main program loop - the entry point of the application."""
    while True:
        display_menu()
        try:
            choice = input("Enter your choice (1-6): ").strip()

            if choice == "1":
                add_book()
            elif choice == "2":
                display_books()
            elif choice == "3":
                search_book()
            elif choice == "4":
                issue_book()
            elif choice == "5":
                return_book()
            elif choice == "6":
                print("Thank you for using the Smart Library Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except (EOFError, KeyboardInterrupt):
            print("\nThank you for using the Smart Library Management System. Goodbye!")
            break


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        main()
