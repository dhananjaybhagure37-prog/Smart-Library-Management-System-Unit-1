# 5. Pseudocode

**Project Title:** Smart Library Management System – Unit 1  
**Course Module:** Python Programming – Unit 1 (Computational Thinking and Basic Program Development)

Below is the structured pseudocode corresponding to every algorithm in [03_algorithms.md](03_algorithms.md) and every function in [library_system.py](../library_system.py).

---

## 5.1 Main Program Loop (`LibrarySystem`)

```text
BEGIN LibrarySystem
    SET library <- empty list

    LOOP forever
        CALL DisplayMenu
        READ choice

        IF choice = "1" THEN
            CALL AddBook(library)
        ELSE IF choice = "2" THEN
            CALL DisplayBooks(library)
        ELSE IF choice = "3" THEN
            CALL SearchBook(library)
        ELSE IF choice = "4" THEN
            CALL IssueBook(library)
        ELSE IF choice = "5" THEN
            CALL ReturnBook(library)
        ELSE IF choice = "6" THEN
            DISPLAY "Thank you for using the Smart Library Management System. Goodbye!"
            EXIT LOOP
        ELSE
            DISPLAY "Invalid choice. Please enter a number between 1 and 6."
        END IF
    END LOOP
END LibrarySystem
```

---

## 5.2 Helper: Find Book by ID (`FindBookById`)

```text
FUNCTION FindBookById(book_list, book_id)
    SET target <- LOWERCASE(TRIM(book_id))
    IF target = "" THEN
        RETURN NULL
    END IF

    FOR EACH book IN book_list DO
        IF LOWERCASE(TRIM(book.book_id)) = target THEN
            RETURN book
        END IF
    END FOR

    RETURN NULL
END FUNCTION
```

---

## 5.3 Add a New Book (`AddBook`)

```text
FUNCTION AddBook(library)
    READ book_id
    SET book_id <- TRIM(book_id)
    IF book_id = "" THEN
        DISPLAY "Error: Book ID cannot be empty."
        RETURN
    END IF

    IF FindBookById(library, book_id) != NULL THEN
        DISPLAY "Error: A book with ID already exists."
        RETURN
    END IF

    READ title
    SET title <- TRIM(title)
    IF title = "" THEN
        DISPLAY "Error: Book Title cannot be empty."
        RETURN
    END IF

    READ author
    SET author <- TRIM(author)
    IF author = "" THEN
        DISPLAY "Error: Author Name cannot be empty."
        RETURN
    END IF

    READ raw_copies
    TRY
        SET total_copies <- INTEGER(TRIM(raw_copies))
    CATCH ValueError
        DISPLAY "Error: Please enter a valid whole number for copies."
        RETURN
    END TRY

    IF total_copies <= 0 THEN
        DISPLAY "Error: Number of copies must be a positive integer."
        RETURN
    END IF

    CREATE record <- {
        book_id: book_id,
        title: title,
        author: author,
        total_copies: total_copies,
        available_copies: total_copies
    }
    APPEND record TO library
    DISPLAY "Book added successfully."
END FUNCTION
```

---

## 5.4 Display All Books (`DisplayBooks`)

```text
FUNCTION DisplayBooks(library)
    IF library IS EMPTY THEN
        DISPLAY "No books available in the library."
        RETURN
    END IF

    DISPLAY formatted header: ID, Title, Author, Total, Available
    DISPLAY divider line

    FOR EACH book IN library DO
        DISPLAY book.book_id, book.title, book.author, book.total_copies, book.available_copies
    END FOR
END FUNCTION
```

---

## 5.5 Search Book by ID or Title (`SearchBook`)

```text
FUNCTION SearchBook(library)
    READ keyword
    SET keyword <- TRIM(keyword)
    IF keyword = "" THEN
        DISPLAY "Error: Search keyword cannot be empty."
        RETURN
    END IF

    SET query <- LOWERCASE(keyword)
    SET matches <- empty list

    FOR EACH book IN library DO
        IF query = LOWERCASE(TRIM(book.book_id)) OR query IN LOWERCASE(book.title) THEN
            APPEND book TO matches
        END IF
    END FOR

    IF matches IS NOT EMPTY THEN
        DISPLAY formatted table of matches
    ELSE
        DISPLAY "No matching book found."
    END IF
END FUNCTION
```

---

## 5.6 Issue a Book (`IssueBook`)

```text
FUNCTION IssueBook(library)
    READ book_id
    SET book_id <- TRIM(book_id)
    IF book_id = "" THEN
        DISPLAY "Error: Book ID cannot be empty."
        RETURN
    END IF

    SET book <- FindBookById(library, book_id)
    IF book = NULL THEN
        DISPLAY "Error: Book ID not found."
        RETURN
    END IF

    IF book.available_copies > 0 THEN
        SET book.available_copies <- book.available_copies - 1
        DISPLAY "Book issued successfully. Available copies now: " + book.available_copies
    ELSE
        DISPLAY "Sorry, book is currently out of stock."
    END IF
END FUNCTION
```

---

## 5.7 Return a Book (`ReturnBook`)

```text
FUNCTION ReturnBook(library)
    READ book_id
    SET book_id <- TRIM(book_id)
    IF book_id = "" THEN
        DISPLAY "Error: Book ID cannot be empty."
        RETURN
    END IF

    SET book <- FindBookById(library, book_id)
    IF book = NULL THEN
        DISPLAY "Error: Book ID not found."
        RETURN
    END IF

    IF book.available_copies < book.total_copies THEN
        SET book.available_copies <- book.available_copies + 1
        DISPLAY "Book returned successfully. Available copies now: " + book.available_copies
    ELSE
        DISPLAY "Error: All copies of this book are already in the library."
    END IF
END FUNCTION
```
