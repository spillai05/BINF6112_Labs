# Academic AI Use Disclosure

**Student Name:** Shanthi Pillai

**Date:** October 8, 2026

**Assignment/Project:** PDB Structure Parser (`pdb_tools` module and `main.py`)

## 1. Overview of AI Assistance

AI assistance (Gemini) was utilized as a collaborative peer editor and debugging assistant throughout the development of the PDB parsing utility. The primary goal was to guide logic design, analyze formatting edge cases, and review error-handling strategy without providing direct copy-paste code solutions, maintaining academic integrity.

## 2. Key Technical Topics & Learning Outcomes

Through interactive dialogue and code review, the following core programming and software engineering concepts were addressed:

1. **CLI Argument Validation:** Implementing standard `argparse` behavior in `main.py` to handle unsupplied or invalid user arguments and exit cleanly with standard usage messages (`sys.stderr`).

2. **Path & System Error Handling:** Using `os.path.isfile` and `os.path.getsize` to detect missing files, directory paths, or empty inputs without relying on standard traceback crashes.

3. **Data Normalization & Formatting:** Using `line.strip()` and `.upper()` to account for whitespace variations, leading spaces, and lower/mixed-case PDB keywords.

4. **Index Boundary Protection:** Guaranteeing list token lengths (`len(fields) >= 6`) inside the generator (`atom_records`) to prevent `IndexError` exceptions in downstream set comprehensions (`f[4]`, `f[5]`).

5. **Set Hashability in Python:** Using immutable `tuple` structures `(f[4], f[5])` rather than mutable lists `[f[4], f[5]]` inside set comprehensions to avoid `TypeError: unhashable type: 'list'`.

## 3. Representative Prompts Used

The following representative prompts illustrate the nature and progression of the AI collaboration:

* **Prompt 1 (Logic Verification):**

  > *"is this good?"* (Submitting initial implementation of `count_atoms`)

* **Prompt 2 (Data Structure Debugging):**

  > *"no, I used parenthesis around f4 f5"* / *"is this good for the 3rd to-do?"* (Clarifying tuple usage vs. list instantiation in set comprehensions)

* **Prompt 3 (CLI & Entry Point Checking):**

  > *"is this a good way to ensure that the user is putting in a path argument in the main file?"* (Evaluating `argparse` vs. `sys.argv[1]`)

* **Prompt 4 (Edge Case Discovery):**

  > *"how do I cover edge cases like the pdb file being in the correct format?"* / *"now are you sure these checks aren't too strict in case there are blanks or spaces users put in the file for readability?"*

* **Prompt 5 (Refinement & Optimization):**

  > *"now, is anything unnecessary or has any edge case not been covered? what about blank lines? should I just tell the parser to continue on?"* / *"i don't want a try/except though, just to write that to stderr"*

## 4. Summary of Code Improvements & Final Architecture

| Component | Initial State / Vulnerability | Final Solution | 
| ----- | ----- | ----- | 
| **`main.py` Entry Point** | `sys.argv[1]` threw unhandled `IndexError` if run with no arguments. | Implemented `argparse.ArgumentParser()` to handle argument requirements automatically. | 
| **Path Verification** | `os.path.exists()` accepted directory paths, causing `IsADirectoryError` upon `open()`. | Replaced with `os.path.isfile()` to verify the target path is a valid regular file. | 
| **`atom_records()`** | Strict `startswith("ATOM")` missed lowercase/indented records; short records caused index panics. | Added `line.strip().upper()`, and filtered out short lines (`len(fields) >= 6`). | 
| **`count_chains()`** | Vulnerable to `IndexError` on malformed records. | Relies on `atom_records` guarantees; extracts distinct chain IDs using set comprehension `{f[4] ...}`. | 
| **`count_residues()`** | Threw `TypeError` from storing lists in sets `{[f[4], f[5]]}`. | Swapped to immutable tuple pairs `{(f[4], f[5]) ...}`. | 

**Student Confirmation:** I certify that all code written for this assignment reflects my own implementation and understanding, developed with guidance from the session documented above.