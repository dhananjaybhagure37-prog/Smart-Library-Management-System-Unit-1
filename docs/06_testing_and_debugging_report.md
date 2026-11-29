# 6. Testing and Debugging Report

**Project Title:** Smart Library Management System – Unit 1  
**Course Module:** Python Programming – Unit 1 (Computational Thinking and Basic Program Development)

---

## 6.1 Testing Strategy

The application in [library_system.py](../library_system.py) was tested systematically using four complementary verification approaches:

1. **Functional Testing:** Verified each of the 6 required menu options (`Add`, `Display`, `Search`, `Issue`, `Return`, `Exit`).
2. **Boundary & Stock-Invariant Testing:** Verified stock limits (`available_copies == 0` blocks issuing; `available_copies == total_copies` blocks returning; `total_copies <= 0` rejected).
3. **Invalid Input & Reliability Testing:** Tested non-numeric copy inputs (`"abc"`), blank inputs (`""`, `"   "`), duplicate Book IDs (including case variants like `"b101"`), non-existent IDs, invalid menu choices (`"9"`), and `EOFError` / `KeyboardInterrupt`.
4. **End-to-End CLI Simulation:** Simulated a complete interactive user session via `unittest.mock.patch("builtins.input", ...)` and captured stdout to verify prompts, formatted tables, and clean loop exit.

---

## 6.2 Errors Identified and Fixed During Development

| # | Bug / Edge Case Identified | Category | Root Cause | Fix Applied in `library_system.py` |
|---|---|---|---|---|
| **1** | Program crashed on non-numeric copy input (`"abc"`) | Runtime (`ValueError`) | Calling `int(input(...))` directly without exception handling | Wrapped conversion inside `try ... except ValueError` in `parse_positive_copies()` and returned a clear error message. |
| **2** | Duplicate Book IDs could overwrite or confuse lookups | Logical error | No uniqueness check before appending to `library` | Added early lookup via `find_book_by_id()` before accepting remaining inputs in `add_book()` and inside `add_book_record()`. |
| **3** | Book could still be issued when `available_copies == 0` | Logical error | Missing lower-bound stock check before decrementing | Added explicit `if book["available_copies"] > 0:` guard in `issue_book_by_id()`. |
| **4** | Returning a book when all copies were already present raised stock above `total_copies` | Logical / Boundary error | Missing upper-bound stock check before incrementing | Added explicit `if book["available_copies"] < book["total_copies"]:` check in `return_book_by_id()`. |
| **5** | Case mismatch between `add_book` (`"B101"` vs `"b101"`) and `search_book` (lowercase) | Consistency error | `add_book`, `issue_book`, and `return_book` used case-sensitive `==`, allowing `"b101"` duplicates | Normalized Book ID comparisons via `.strip().lower()` inside shared `find_book_by_id()` helper. |
| **6** | Empty search keyword (`""`) matched every book in `library` | Logical error | In Python, `"" in title.lower()` evaluates to `True` for all strings | Rejected empty/whitespace-only search keywords early in `search_book()` and `search_books_by_keyword()`. |
| **7** | Empty Book ID, Title, or Author or boolean copy values accepted | Input validation gap | Only `.strip()` was applied without emptiness checks; `isinstance(True, int)` is `True` in Python | Added non-empty guards for `book_id`, `title`, `author`, and explicit `isinstance(raw_copies, bool)` rejection in `parse_positive_copies()`. |
| **8** | Pressing `Ctrl+C` or reaching `EOF` caused an unhandled traceback | Reliability gap | `input()` inside `main()` and sub-prompts was unprotected | Wrapped the menu loop body in `try ... except (EOFError, KeyboardInterrupt):` for graceful exit. |

---

## 6.3 Automated Test Execution Summary

**Test Suite File:** [tests/test_library_system.py](../tests/test_library_system.py)  
**Command Executed:**
```bash
python -m unittest discover -s tests -v
```

**Observed Summary:**
- **Total Automated Tests Run:** `14`
- **Passed:** `14`
- **Failed:** `0`
- **Errors:** `0`
- **Status:** `OK`

All Unit 1 functional requirements (`FR-1` to `FR-6`) and non-functional requirements (`NFR-1` to `NFR-5`) are verified and passing. Detailed test cases and the dry-run trace table are documented in [tests/test_cases_and_dry_run.md](../tests/test_cases_and_dry_run.md).
