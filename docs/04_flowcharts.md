# 4. Flowcharts

**Project Title:** Smart Library Management System – Unit 1  
**Course Module:** Python Programming – Unit 1 (Computational Thinking and Basic Program Development)

Standard flowchart symbols used across both the visual PNG diagrams and Mermaid specifications:
- **Oval / Rounded Capsule:** `[START]` / `[STOP]` terminal points
- **Parallelogram:** Input / Output (`READ` / `DISPLAY`)
- **Rectangle:** Processing step (assignment, update, append)
- **Diamond:** Decision branch (`Yes` / `No`)

High-resolution PNG diagrams are stored in [docs/flowcharts/](flowcharts/) and can be regenerated using [scripts/generate_flowcharts.py](../scripts/generate_flowcharts.py).

---

## 4.1 Main Program Menu Loop

![Flowchart 1: Main Program Menu Loop](flowcharts/flowchart_01_main_menu.png)

```mermaid
flowchart TD
    A([START]) --> B[Initialize library = empty list]
    B --> C[/DISPLAY Menu Options 1 to 6/]
    C --> D[/READ choice/]
    D --> E{choice == 1..5?}
    E -- Yes --> F[Execute selected library function]
    F --> C
    E -- No --> G{choice == 6?}
    G -- Yes --> H[/DISPLAY Goodbye message/]
    H --> Z([STOP])
    G -- No --> I[/DISPLAY Invalid choice message/]
    I --> C
```

---

## 4.2 Add a New Book

### Structured Flow Representation
```text
[ START ]
    |
Input Book ID
    |
<Book ID empty OR already exists?> -- Yes --> Display Error --> [ END ]
    | No
Input Title, Author, Total Copies
    |
<Title & Author non-empty AND Copies positive integer?> -- No --> Display Error --> [ END ]
    | Yes
Create book dict with available_copies = total_copies
    |
Append book dict to library list
    |
Display Success Message
    |
[ END ]
```

![Flowchart 2: Add a New Book](flowcharts/flowchart_02_add_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ book_id/]
    B --> C{book_id empty or exists in library?}
    C -- Yes --> D[/DISPLAY Error message/]
    C -- No --> E[/READ title, author, total_copies/]
    E --> F{title/author valid & copies > 0 int?}
    F -- No --> G[/DISPLAY Validation error/]
    F -- Yes --> H[Create record with available_copies = total_copies]
    H --> I[Append record to library]
    I --> J[/DISPLAY Book added successfully/]
    D & G & J --> Z([STOP])
```

---

## 4.3 Display All Books

![Flowchart 3: Display All Books](flowcharts/flowchart_03_display_books.png)

```mermaid
flowchart TD
    A([START]) --> B{Is library empty?}
    B -- Yes --> C[/DISPLAY No books available/]
    B -- No --> D[/DISPLAY formatted table header/]
    D --> E{More books in library?}
    E -- Yes --> F[/DISPLAY book ID, Title, Author, Total, Available/]
    F --> E
    E -- No --> Z([STOP])
    C --> Z
```

---

## 4.4 Search Book by ID or Title

![Flowchart 4: Search Book by ID or Title](flowcharts/flowchart_04_search_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ keyword/]
    B --> C{Is keyword empty?}
    C -- Yes --> D[/DISPLAY Keyword cannot be empty/]
    C -- No --> E[Set matches = empty list, query = lowercase keyword]
    E --> F{More books in library?}
    F -- Yes --> G{query == book_id OR query in title?}
    G -- Yes --> H[Append book to matches]
    H --> F
    G -- No --> F
    F -- No --> I{matches non-empty?}
    I -- Yes --> J[/DISPLAY matching books table/]
    I -- No --> K[/DISPLAY No matching book found/]
    D & J & K --> Z([STOP])
```

---

## 4.5 Issue a Book

### Structured Flow Representation
```text
[ START ]
    |
Input Book ID
    |
<Book ID found in library?> -- No --> Display "Book ID not found" --> [ END ]
    | Yes
<available_copies > 0?> -- No --> Display "Out of stock" --> [ END ]
    | Yes
available_copies = available_copies - 1
    |
Display Issue Confirmation Message
    |
[ END ]
```

![Flowchart 5: Issue a Book](flowcharts/flowchart_05_issue_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ book_id/]
    B --> C{Book ID found in library?}
    C -- No --> D[/DISPLAY Book ID not found/]
    C -- Yes --> E{available_copies > 0?}
    E -- No --> F[/DISPLAY Out of stock/]
    E -- Yes --> G[available_copies = available_copies - 1]
    G --> H[/DISPLAY Book issued successfully/]
    D & F & H --> Z([STOP])
```

---

## 4.6 Return a Book

![Flowchart 6: Return a Book](flowcharts/flowchart_06_return_book.png)

```mermaid
flowchart TD
    A([START]) --> B[/READ book_id/]
    B --> C{Book ID found in library?}
    C -- No --> D[/DISPLAY Book ID not found/]
    C -- Yes --> E{available_copies < total_copies?}
    E -- No --> F[/DISPLAY All copies already in library/]
    E -- Yes --> G[available_copies = available_copies + 1]
    G --> H[/DISPLAY Book returned successfully/]
    D & F & H --> Z([STOP])
```
