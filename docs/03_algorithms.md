# 3. Algorithm Design

**Project Title:** Smart Library Management System – Unit 1  
**Course Module:** Python Programming – Unit 1 (Computational Thinking and Basic Program Development)

This document defines step-by-step plain-language algorithms for every module and function in `library_system.py`.

---

## Algorithm 3.1: Main Program Menu Loop (`main` & `display_menu`)

1. Start.
2. Initialize an empty list `library = []` to hold book records.
3. Begin an infinite loop (`while True`).
4. Display the numbered menu (`1` Add a New Book, `2` Display All Books, `3` Search Book by ID or Title, `4` Issue a Book, `5` Return a Book, `6` Exit).
5. Read the user's `choice` (trimmed of extra spaces).
6. If `choice == "1"`, call `add_book()`.
7. Else if `choice == "2"`, call `display_books()`.
8. Else if `choice == "3"`, call `search_book()`.
9. Else if `choice == "4"`, call `issue_book()`.
10. Else if `choice == "5"`, call `return_book()`.
11. Else if `choice == "6"`, display a goodbye message and exit the loop (`break`).
12. Else, display `"Invalid choice. Please enter a number between 1 and 6."`
13. Repeat from Step 4 until Option `6` (or interrupt) terminates the loop.
14. Stop.

---

## Algorithm 3.2: Helper – Find Book by ID (`find_book_by_id`)

1. Start with inputs `book_list` and `book_id`.
2. Clean `book_id` by stripping whitespace and converting to lowercase (`target_id`).
3. If `target_id` is empty, return `None`.
4. For each `book` dictionary in `book_list`:
   - Compare `book["book_id"].strip().lower()` with `target_id`.
   - If they match, return `book`.
5. After the loop finishes without a match, return `None`.
6. Stop.

---

## Algorithm 3.3: Add a New Book (`add_book` & `add_book_record`)

1. Start.
2. Input `book_id` and remove leading/trailing whitespace.
3. If `book_id` is empty, display `"Error: Book ID cannot be empty."` and stop.
4. Search `library` using `find_book_by_id(library, book_id)`.
5. If a matching book is returned (Book ID already exists), display `"Error: A book with ID '<book_id>' already exists."` and stop.
6. Input `title` and remove whitespace. If empty, display `"Error: Book Title cannot be empty."` and stop.
7. Input `author` and remove whitespace. If empty, display `"Error: Author Name cannot be empty."` and stop.
8. Input `total_copies` as text and attempt to convert it to an integer using `int()`.
   - If conversion raises `ValueError`, display `"Error: Please enter a valid whole number for copies."` and stop.
   - If `total_copies <= 0`, display `"Error: Number of copies must be a positive integer."` and stop.
9. Create a new book dictionary with:
   - `book_id`, `title`, `author`, `total_copies`, and `available_copies = total_copies`.
10. Append the dictionary to `library`.
11. Display `"Book '<title>' added successfully."`
12. Stop.

---

## Algorithm 3.4: Display All Books (`display_books` & `format_books_table`)

1. Start.
2. Check whether `library` is empty.
3. If empty, display `"No books available in the library."` and stop.
4. Otherwise, display a formatted header row (`ID`, `Title`, `Author`, `Total`, `Available`) followed by a horizontal divider line.
5. For each `book` dictionary in `library`:
   - Print `book_id`, `title`, `author`, `total_copies`, and `available_copies` aligned into columns.
6. Stop.

---

## Algorithm 3.5: Search Book by ID or Title (`search_book` & `search_books_by_keyword`)

1. Start.
2. Input `keyword` and strip leading/trailing whitespace.
3. If `keyword` is empty, display `"Error: Search keyword cannot be empty."` and stop.
4. Convert `keyword` to lowercase (`query`) and initialize an empty list `matches = []`.
5. For each `book` in `library`:
   - Check if `query == book["book_id"].strip().lower()` **OR** `query` is a substring of `book["title"].lower()`.
   - If either condition is true, append `book` to `matches`.
6. After checking all books:
   - If `matches` is non-empty, display the matching books in the formatted table.
   - Else, display `"No matching book found."`
7. Stop.

---

## Algorithm 3.6: Issue a Book – Availability Check (`issue_book` & `issue_book_by_id`)

1. Start.
2. Input `book_id` to issue and strip whitespace.
3. If `book_id` is empty, display `"Error: Book ID cannot be empty."` and stop.
4. Locate the book in `library` using `find_book_by_id(library, book_id)`.
5. If not found (`None`), display `"Error: Book ID '<book_id>' not found."` and stop.
6. Check availability:
   - If `book["available_copies"] > 0`:
     - Decrease `book["available_copies"]` by `1`.
     - Display confirmation message with the updated `available_copies`.
   - Else (`available_copies == 0`):
     - Display `"Sorry, '<title>' is currently out of stock."`
7. Stop.

---

## Algorithm 3.7: Return a Book – Stock Capacity Check (`return_book` & `return_book_by_id`)

1. Start.
2. Input `book_id` to return and strip whitespace.
3. If `book_id` is empty, display `"Error: Book ID cannot be empty."` and stop.
4. Locate the book in `library` using `find_book_by_id(library, book_id)`.
5. If not found (`None`), display `"Error: Book ID '<book_id>' not found."` and stop.
6. Check whether any copy is actually issued out:
   - If `book["available_copies"] < book["total_copies"]`:
     - Increase `book["available_copies"]` by `1`.
     - Display confirmation message with the updated `available_copies`.
   - Else (`available_copies == total_copies`):
     - Display `"Error: All copies of this book are already in the library."`
7. Stop.

---

## Complexity Summary (For Viva Explanation)

- **Time Complexity:** `find_book_by_id`, `display_books`, and `search_books_by_keyword` traverse the `library` list once using a `for` loop, so each operation runs in $O(n)$ linear time where $n$ is the number of book titles in `library`.
- **Space Complexity:** Storing $n$ book dictionaries in `library` takes $O(n)$ memory.
- **Why Lists + Dictionaries in Unit 1?** Lists preserve insertion order and support simple iteration with `for` loops, while dictionaries let beginners access fields cleanly by readable key names (`book["title"]`, `book["available_copies"]`) instead of cryptic numeric indices.
