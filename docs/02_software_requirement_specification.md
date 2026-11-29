# 2. Software Requirement Specification (SRS)

**Project Title:** Smart Library Management System – Unit 1  
**Course Module:** Python Programming – Unit 1 (Computational Thinking and Basic Program Development)

---

## 2.1 Functional Requirements

| Req ID | Requirement | Input / Trigger | Expected System Behavior |
|---|---|---|---|
| **FR-1** | **Add a New Book** | Menu Option `1` + Book ID, Title, Author, Total Copies | Validate that Book ID, Title, and Author are non-empty, Book ID is unique (case-insensitive), and Total Copies is a positive integer (`> 0`). Create a book record with `available_copies = total_copies` and append it to the library list. |
| **FR-2** | **Display All Books** | Menu Option `2` | If the library list is empty, display `"No books available in the library."` Otherwise, display a cleanly aligned table showing `ID`, `Title`, `Author`, `Total`, and `Available` copies for every book. |
| **FR-3** | **Search Book by ID or Title** | Menu Option `3` + Search Keyword | Reject an empty keyword with an informative message. Otherwise, perform a case-insensitive search checking for an exact `book_id` match or a substring match inside `title`. Display matching rows in a formatted table, or `"No matching book found."` |
| **FR-4** | **Issue a Book** | Menu Option `4` + Book ID | Locate the book by `book_id`. If not found, display an error. If `available_copies > 0`, decrement `available_copies` by `1` and confirm the issue. Otherwise, display an out-of-stock message without modifying counts. |
| **FR-5** | **Return a Book** | Menu Option `5` + Book ID | Locate the book by `book_id`. If not found, display an error. If `available_copies < total_copies`, increment `available_copies` by `1` and confirm the return. Otherwise, display an error stating all copies are already in the library. |
| **FR-6** | **Exit Application** | Menu Option `6` (or `EOF`/`Ctrl+C`) | Print a polite goodbye message and terminate the main menu loop safely without uncaught exceptions. |

---

## 2.2 Non-Functional Requirements

| Req ID | Quality Attribute | Specification |
|---|---|---|
| **NFR-1** | **Ease of Use** | Simple numbered menu (`1` to `6`) with clear prompts so a librarian needs no prior technical training. |
| **NFR-2** | **Reliability** | The system must never crash on invalid input (non-numeric copy counts, blank entries, invalid menu options, missing Book IDs, or keyboard interrupts). |
| **NFR-3** | **Accuracy** | Stock invariants must hold at all times: `0 <= available_copies <= total_copies`, `total_copies > 0`, and no duplicate Book IDs. |
| **NFR-4** | **Simplicity** | Lightweight console-based interface with clear status messages, tabular alignment, and zero external runtime dependencies. |
| **NFR-5** | **Maintainability** | Code organized into small, single-purpose, well-documented Python functions that map directly to the Unit 1 algorithms and pseudocode. |

---

## 2.3 Data Representation (Book Record Schema)

All book records are stored in an in-memory Python list named `library`. Each element of `library` is a dictionary representing one book title:

| Field Key | Python Type | Constraints & Initial Value | Description |
|---|---|---|---|
| `book_id` | `str` | Required, non-empty, unique (case-insensitive) | Unique catalog identifier (e.g., `"B101"`) |
| `title` | `str` | Required, non-empty | Full title of the book (e.g., `"Python Programming"`) |
| `author` | `str` | Required, non-empty | Author name (e.g., `"R. Nair"`) |
| `total_copies` | `int` | Required, positive integer (`> 0`) | Total copies owned by the library |
| `available_copies` | `int` | `0 <= available_copies <= total_copies`; starts equal to `total_copies` | Copies currently available on the shelf |

---

## 2.4 System Constraints & Assumptions

1. **Execution Environment:** Python 3.8+ standard library (`sys` only; optional `matplotlib` is used strictly by the offline flowchart image generator script).
2. **Storage Model:** In-memory session storage (`library = []`) as specified in Unit 1. Data exists while the program is running.
3. **Single-Copy Transactions:** Each issue or return operation updates `available_copies` by `1` copy per transaction.
4. **Menu Handling:** Leading and trailing whitespace is trimmed from all inputs via `.strip()`.
