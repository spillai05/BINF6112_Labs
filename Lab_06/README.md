# Lab 06 — Filtering a Gene Table with Comprehensions

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Sep 24, 2026 · Mini-Project 06 · in-person, 5:30–6:45 PM**

Gene tables arrive as CSV files, and you constantly filter and summarize them. In this lab you use list and generator comprehensions to pull the GC-rich genes out of a table and report a summary — concise, readable data wrangling.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 12: Comprehensions \& Lambdas).

## Where this goes

Add a `Lab_06/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_06"`.

## What is in this folder

- `data/genes.csv` — the gene table (columns: gene, length, gc).
- `gene_filter.py` — **the template you complete**, with comprehension `# TODO`s.
- `expected_output.txt` — what your finished program should print.
- `Lab_06.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `gene_filter.py` using **comprehensions** so that, given the gene table, it prints:

1. the **GC-rich genes** (those with `gc > 0.5`), sorted, and
2. the **mean length** of those GC-rich genes.

Read the table with `csv.DictReader`, then use comprehensions for the filtering and the summary.

Run it from the terminal:

```bash
python3 gene_filter.py data/genes.csv
```

Your output should match `expected_output.txt`:

```
GC-rich genes: BRCA1, EGFR, TP53
mean length of GC-rich genes: 4825.33
```

## Tips

- `csv.DictReader` gives each row as a dict keyed by column name.
- Values from CSV are strings — convert with `float(row['gc'])` and `int(row['length'])`.
- Filter: `[row for row in rows if float(row['gc']) > 0.5]`.
- A generator comprehension inside `sum(...)` or `sorted(...)` avoids a temporary list.

## Stretch goals (optional)

- Also print the **AT-rich** genes (gc ≤ 0.5).
- Write the GC-rich rows to a new CSV with `csv.DictWriter`.
- Use a `lambda` to sort the GC-rich genes by length instead of by name.

## How to submit

- Keep your work in your **private repo**, in the `Lab_06/` subdirectory.
- **On Canvas:** compress the `Lab_06/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Code/Pseudocode Quality** (SLO 1) | Are comprehensions used cleanly for the filter and the summary (not manual loops)? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt`? |
| **Problem-Solving Approach** (SLO 1) | Are CSV values converted to the right types before comparing/averaging? |
| **Documentation** (SLO 3) | Are the comprehensions readable, with a comment where helpful? |

**How to earn points**

- **Exemplary / Proficient:** comprehensions are used for both the filter and the summary, types are converted correctly, and the output matches the expected values.

**How to lose points**

- **Needs Improvement:** manual loops are used where a comprehension was asked for, or a type conversion is missing (comparing strings instead of numbers).
- **Unsatisfactory:** the script does not run, or the results are largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


