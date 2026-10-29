# Lab 11 — Alignment Conservation with NumPy

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Oct 29, 2026 · Mini-Project 11 · in-person, 5:30–6:45 PM**

A multiple sequence alignment is a matrix of characters, and per-column statistics reveal which positions are conserved and which vary. In this lab you read a PHYLIP alignment into a NumPy matrix and compute column conservation with axis operations.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 21: NumPy II).

## Where this goes

Add a `Lab_11/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_11"`.

## What is in this folder

- `data/alignment.phy` — a relaxed PHYLIP alignment (header line, then name + sequence).
- `conservation.py` — **the template you complete** (fill the NumPy axis `# TODO`s).
- `expected_output.txt` — what your finished program should print.
- `Lab_11.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `conservation.py` so that, given a PHYLIP alignment, it prints the **alignment size**, the number of **fully conserved columns**, and the **1-based positions of the variable columns**.

Build a matrix (rows = sequences, columns = positions) and use `axis=0` reductions.

Run it from the terminal:

```bash
python3 conservation.py data/alignment.phy
```

Your output should match `expected_output.txt`:

```
alignment: 4 sequences x 8 columns
fully conserved columns: 7
variable columns (1-based): [8]
```

## Tips

- `mat == mat[0]` compares every row to the first; `.mean(axis=0)` gives a per-column fraction.
- A column is fully conserved when its fraction is `1.0`.
- `np.where(cons < 1.0)[0]` gives 0-based variable positions; add 1 for 1-based.
- Remember: `axis=0` collapses rows (per-column result).

## Stretch goals (optional)

- Report the **consensus** base of each column (most common).
- Compute conservation against the column consensus rather than the first row.
- Handle alignments with gap characters (`-`).

## How to submit

- Keep your work in your **private repo**, in the `Lab_11/` subdirectory.
- **On Canvas:** compress the `Lab_11/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Do you use the correct axis (0) for per-column statistics? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt` (conserved count and variable positions)? |
| **Code Efficiency or Optimization** (SLO 2) | Are the statistics computed with vectorized axis operations, not nested loops? |
| **Documentation** (SLO 3) | Is the matrix/axis logic readable and briefly explained? |

**How to earn points**

- **Exemplary / Proficient:** the matrix is built correctly and per-column conservation uses `axis=0`, giving the right conserved count and 1-based variable positions.

**How to lose points**

- **Needs Improvement:** the wrong axis is used, or the variable positions are off by one (0- vs 1-based).
- **Unsatisfactory:** the script does not run, or the conservation is largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


