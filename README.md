# Smart Library Management System – Unit 1

**Course:** Python Programming – Unit 1 (Computational Thinking and Basic Program Development)  
**Repository Name:** `Smart-Library-Management-System-Unit-1`

A beginner-friendly, console-based, menu-driven Python prototype that digitizes core college library book tracking using **Python fundamentals**—variables, conditional statements (`if`/`elif`/`else`), loops (`while`, `for`), exception handling (`try`/`except`), functions, lists, and simple book dictionaries.

> **Standalone Unit 1 Project:** This repository strictly implements the Unit 1 assignment deliverables and contains no Unit 2 files or advanced data-structure extensions.

---

## Core Menu Features

```text
===== SMART LIBRARY MANAGEMENT SYSTEM =====
1. Add a New Book
2. Display All Books
3. Search Book by ID or Title
4. Issue a Book
5. Return a Book
6. Exit
```

1. **Add a New Book:** Validates unique Book ID (case-insensitive), non-empty Title & Author, and positive whole-number copy count; initializes `available_copies = total_copies`.
2. **Display All Books:** Prints an aligned table (`ID`, `Title`, `Author`, `Total`, `Available`) or notifies the user when the library is empty.
3. **Search Book by ID or Title:** Supports case-insensitive exact Book ID lookup and partial Title keyword search.
4. **Issue a Book:** Decrements `available_copies` by `1` only when `available_copies > 0`; otherwise displays an out-of-stock message.
5. **Return a Book:** Increments `available_copies` by `1` only when `available_copies < total_copies`; prevents returning copies above total owned stock.
6. **Exit:** Safely terminates the menu loop with a goodbye message (also handles `Ctrl+C` / `EOF` cleanly).

---

## Project Folder Structure

```text
Smart-Library-Management-System-Unit-1/
├── library_system.py                          # Main menu-driven Python source file
├── requirements.txt                           # Zero runtime dependencies (stdlib only)
├── .gitignore
├── README.md
├── docs/
│   ├── 01_business_problem_statement.md       # Deliverable 1: Business Problem Statement
│   ├── 02_software_requirement_specification.md # Deliverable 2: SRS (FR, NFR, Schema)
│   ├── 03_algorithms.md                       # Deliverable 3: Step-by-step Algorithms
│   ├── 04_flowcharts.md                       # Deliverable 4: Flowcharts (ASCII, Mermaid, PNG)
│   ├── 05_pseudocode.md                       # Deliverable 5: Structured Pseudocode
│   ├── 06_testing_and_debugging_report.md     # Deliverable 6: Testing & Debugging Report
│   └── flowcharts/
│       ├── flowchart_01_main_menu.png
│       ├── flowchart_02_add_book.png
│       ├── flowchart_03_display_books.png
│       ├── flowchart_04_search_book.png
│       ├── flowchart_05_issue_book.png
│       └── flowchart_06_return_book.png
├── scripts/
│   └── generate_flowcharts.py                 # Optional script to regenerate PNG flowcharts
└── tests/
    ├── __init__.py
    ├── test_cases_and_dry_run.md              # Test Cases Matrix & Variable Trace Dry Run
    └── test_library_system.py                 # Automated unittest suite (14 tests)
```

---

## Quick Start & Verification

Requires **Python 3.8+** (uses only the Python Standard Library; `matplotlib` is optional and only needed if you regenerate the flowchart PNGs).

### 1. Run the Interactive Library Application
```bash
python library_system.py
```

### 2. Run the Non-Interactive Dry-Run Demo
```bash
python library_system.py --demo
```

### 3. Run the Automated Unit & CLI Tests
```bash
python -m unittest discover -s tests -v
```

### 4. Regenerate Flowchart PNGs (Optional)
```bash
python scripts/generate_flowcharts.py
```

---

## Unit 1 Deliverables Index

| # | Deliverable | File Path |
|---|---|---|
| 1 | Business Problem Statement | [docs/01_business_problem_statement.md](docs/01_business_problem_statement.md) |
| 2 | Software Requirement Specification | [docs/02_software_requirement_specification.md](docs/02_software_requirement_specification.md) |
| 3 | Algorithms (All Functions) | [docs/03_algorithms.md](docs/03_algorithms.md) |
| 4 | Flowcharts (+ 6 High-Res PNGs) | [docs/04_flowcharts.md](docs/04_flowcharts.md) |
| 5 | Pseudocode | [docs/05_pseudocode.md](docs/05_pseudocode.md) |
| 6 | Complete Python Source Code | [library_system.py](library_system.py) |
| 7 | Testing & Debugging Report | [docs/06_testing_and_debugging_report.md](docs/06_testing_and_debugging_report.md) |
| 8 | Test Cases & Dry Run Trace Table | [tests/test_cases_and_dry_run.md](tests/test_cases_and_dry_run.md) |
| 9 | Automated Test Suite | [tests/test_library_system.py](tests/test_library_system.py) |

---

## Viva Explanation Guide (Quick Revision)

- **How are books stored?**  
  In a global list named `library`. Each item is a dictionary with 5 keys: `book_id`, `title`, `author`, `total_copies`, and `available_copies`.
- **Why do we separate `total_copies` and `available_copies`?**  
  `total_copies` records how many copies the library owns, while `available_copies` tracks how many are currently on the shelf (`0 <= available_copies <= total_copies`).
- **How are crashes prevented on bad input?**  
  `parse_positive_copies()` uses `try ... except ValueError` around `int(...)` and verifies `copies > 0`. Empty strings and duplicate Book IDs are rejected before saving.
- **How does search work for both ID and Title?**  
  `search_books_by_keyword()` converts the input to lowercase once and checks every book in `library` for either an exact `book_id` match or a partial `title` substring match.
- **Why use helper functions like `find_book_by_id()`?**  
  Adding, issuing, and returning all need to look up a book by ID. Sharing `find_book_by_id()` avoids repeating the same `for` loop three times and keeps each menu function short and clear.

---

## Git & GitHub Setup

```bash
git init
git add .
git commit -m "Initial commit: Smart Library Management System - Unit 1"
git branch -M main
git remote add origin https://github.com/<your-username>/Smart-Library-Management-System-Unit-1.git
git push -u origin main
```
