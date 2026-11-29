# Test Cases and Dry Run Report

**Project Title:** Smart Library Management System – Unit 1  
**Test Suite:** [test_library_system.py](test_library_system.py)

---

## 1. Functional & Boundary Test Cases

| TC # | Test Action | Input Provided | Expected Result | Actual Result |
|---|---|---|---|---|
| **TC-01** | Add a new book (valid) | ID: `B101`, Title: `Python Programming`, Author: `R. Nair`, Copies: `3` | Book added; `total_copies = 3`, `available_copies = 3` | **Pass** – Book added successfully |
| **TC-02** | Reject duplicate Book ID | ID: `B101` (and case variant `b101`) | Error displayed; duplicate record not added | **Pass** – Duplicate rejected |
| **TC-03** | Reject non-numeric copies | ID: `B102`, Copies: `"abc"` | Friendly integer validation error; no crash | **Pass** – `ValueError` caught cleanly |
| **TC-04** | Reject zero, negative, or empty fields | Empty ID/Title/Author, Copies: `0`, `-4` | Validation error displayed; record rejected | **Pass** – All invalid inputs blocked |
| **TC-05** | Display all books (empty & populated) | Menu Option `2` | Empty notice when empty; formatted table when populated | **Pass** – Aligned table rendered |
| **TC-06** | Search existing book by Title or ID | Keyword: `"python"`, `"b102"` | Matching book row(s) displayed case-insensitively | **Pass** – Exact & partial match returned |
| **TC-07** | Search non-existing / blank keyword | Keyword: `"Chemistry"`, `"   "` | `"No matching book found."` / empty keyword error | **Pass** – Handled cleanly |
| **TC-08** | Issue available book | Menu Option `4`, ID: `B101` (`available = 3`) | Copy issued; `available_copies` becomes `2` | **Pass** – Availability decremented |
| **TC-09** | Issue out-of-stock / missing book | ID: `B101` (`available = 0`), ID: `B999` | `"out of stock"` message / `"Book ID not found"` | **Pass** – Issue blocked cleanly |
| **TC-10** | Return an issued book | Menu Option `5`, ID: `b101` (`available < total`) | Copy returned; `available_copies` incremented by `1` | **Pass** – Availability restored |
| **TC-11** | Return when all copies already present | ID: `B102` (`available == total`) | Error: all copies already in the library | **Pass** – Return blocked cleanly |
| **TC-12** | Invalid menu choice & clean exit | Choice: `"9"`, then Choice: `"6"` | `"Invalid choice..."` re-prompts menu; `"6"` exits safely | **Pass** – Clean loop & termination |

---

## 2. Step-by-Step Dry Run (Variable Trace Table)

The following trace table walks through the core library state (`library` list) step by step from program start:

| Step | Action | User Input | `len(library)` | Target Book State Before | Target Book State After | Console Output / Outcome |
|---|---|---|---|---|---|---|
| **1** | Program Start | — | `0` | — | — | Main menu displayed (`1` to `6`) |
| **2** | Display All (`2`) | `choice = "2"` | `0` | — | — | `"No books available in the library."` |
| **3** | Add Book (`1`) | `B101`, `Python Programming`, `R. Nair`, `3` | `1` | Not present | `total=3, available=3` | `"Book 'Python Programming' added successfully."` |
| **4** | Add Book (`1`) | `B102`, `Computational Thinking`, `J. Wing`, `1` | `2` | Not present | `total=1, available=1` | `"Book 'Computational Thinking' added successfully."` |
| **5** | Add Duplicate (`1`) | `B101` | `2` | `total=3, available=3` | Unchanged | `"Error: A book with ID 'B101' already exists."` |
| **6** | Search (`3`) | `keyword = "Python"` | `2` | — | Unchanged | Displays `B101` row in table |
| **7** | Issue Book (`4`) | `book_id = "B101"` | `2` | `total=3, available=3` | `total=3, available=2` | `"Book 'Python Programming' issued successfully. Available copies now: 2."` |
| **8** | Issue Book (`4`) | `book_id = "B102"` | `2` | `total=1, available=1` | `total=1, available=0` | `"Book 'Computational Thinking' issued successfully. Available copies now: 0."` |
| **9** | Issue Out of Stock (`4`) | `book_id = "B102"` | `2` | `total=1, available=0` | Unchanged (`0`) | `"Sorry, 'Computational Thinking' is currently out of stock."` |
| **10** | Return Book (`5`) | `book_id = "B101"` | `2` | `total=3, available=2` | `total=3, available=3` | `"Book 'Python Programming' returned successfully. Available copies now: 3."` |
| **11** | Return Full Book (`5`) | `book_id = "B101"` | `2` | `total=3, available=3` | Unchanged (`3`) | `"Error: All copies of this book are already in the library."` |
| **12** | Exit (`6`) | `choice = "6"` | `2` | — | — | `"Thank you for using the Smart Library Management System. Goodbye!"` |

---

## 3. Sample Console Dry Run Output (`python library_system.py --demo`)

```text
===== SMART LIBRARY MANAGEMENT SYSTEM (DRY RUN DEMO) =====

[1] Adding books...
Book 'Python Programming' added successfully.
Book 'Computational Thinking' added successfully.
Book 'Clean Problem Solving' added successfully.

[2] Testing validation (duplicate ID and invalid copies)...
Error: A book with ID 'B101' already exists.
Error: Please enter a valid whole number for copies.

[3] Displaying all books...
ID        Title                       Author                Total   Available 
------------------------------------------------------------------------------
B101      Python Programming          R. Nair               3       3         
B102      Computational Thinking      J. Wing               1       1         
B103      Clean Problem Solving       A. Kulkarni           2       2         

[4] Searching by Title ('Python') and by ID ('B102')...
ID        Title                       Author                Total   Available 
------------------------------------------------------------------------------
B101      Python Programming          R. Nair               3       3         

ID        Title                       Author                Total   Available 
------------------------------------------------------------------------------
B102      Computational Thinking      J. Wing               1       1         

[5] Issuing books (normal and out-of-stock check)...
Book 'Python Programming' issued successfully. Available copies now: 2.
Book 'Computational Thinking' issued successfully. Available copies now: 0.
Sorry, 'Computational Thinking' is currently out of stock.

[6] Returning books (normal and all-copies-present check)...
Book 'Python Programming' returned successfully. Available copies now: 3.
Error: All copies of this book are already in the library.

[7] Final library state:
ID        Title                       Author                Total   Available 
------------------------------------------------------------------------------
B101      Python Programming          R. Nair               3       3         
B102      Computational Thinking      J. Wing               1       0         
B103      Clean Problem Solving       A. Kulkarni           2       2         
```

---

## 4. How to Re-Run Automated Verification

```bash
# Run all 14 unit and CLI integration tests
python -m unittest discover -s tests -v

# Run non-interactive dry-run demonstration
python library_system.py --demo
```
