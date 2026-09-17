# Lab 05 — Refactoring a BED Interval Script

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Sep 17, 2026 · Mini-Project 05 · in-person, 5:30–6:45 PM**

You inherit a working-but-ugly script that summarizes genomic intervals in a BED file. In this lab you **refactor** it into clean, type-hinted Python — same behavior, much better code. This is exactly the kind of cleanup you do to code you plan to keep.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 10: Type Hints \& Clean Code).

## Where this goes

Add a `Lab_05/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_05"`.

## What is in this folder

- `data/regions.bed` — the BED file of genomic intervals (chrom, start, end).
- `bed_summary.py` — **the messy script you refactor** (it already works).
- `expected_output.txt` — what your finished program should print.
- `Lab_05.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

The provided `bed_summary.py` **works** but is messy. Refactor it so it still prints the same output, but is clean, readable, type-hinted Python:

- add **type hints** to the functions,
- use **meaningful names**,
- split the work into **small, single-purpose functions**,
- add a **module docstring** and a comment on the non-obvious line.

A BED interval is 0-based half-open, so its length is `end - start`.

Run it from the terminal:

```bash
python3 bed_summary.py data/regions.bed
```

Your output should match `expected_output.txt`:

```
intervals: 4
total covered bp: 1750
```

## Tips

- Run it first to see the target output, then improve the code without changing that output.
- A good split: a function that computes one interval's length, a function that summarizes the file, and a `main`.
- Type hints: `def summarize(path: str) -> tuple[int, int]:`.
- Follow PEP 8 (Class 10): snake_case names, spaces around operators.

## Stretch goals (optional)

- Add a guard for a missing file (clear error to stderr, non-zero exit).
- Report the **mean** interval length as well.
- Add a one-line docstring to each function.

## How to submit

- Keep your work in your **private repo**, in the `Lab_05/` subdirectory.
- **On Canvas:** compress the `Lab_05/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Code/Pseudocode Quality** (SLO 1) | Is the refactored code clean, well-named, and split into small functions? |
| **Documentation** (SLO 3) | Are type hints, a module docstring, and helpful comments present? |
| **Correctness or Functionality** (SLO 2) | Does the refactored script still produce the same correct output? |
| **Code Efficiency or Optimization** (SLO 2) | Is the logic tidy and non-redundant, following good practice? |

**How to earn points**

- **Exemplary / Proficient:** the code is cleanly structured with meaningful names and small functions, carries type hints and a docstring, and produces exactly the same correct output as before.

**How to lose points**

- **Needs Improvement:** the refactor is superficial (renamed a variable or two), type hints are missing, or the structure is still one tangled function.
- **Unsatisfactory:** the refactor breaks the output, or no meaningful cleanup was done.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


