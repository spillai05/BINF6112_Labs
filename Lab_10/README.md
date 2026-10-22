# Lab 10 — Nucleotide Composition with NumPy

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Oct 22, 2026 · Mini-Project 10 · in-person, 5:30–6:45 PM**

How is a set of sequences composed? In this lab you use NumPy to count each nucleotide across all sequences of a FASTA and compute the overall GC fraction — vectorized, with no per-base Python loop.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 19: NumPy I).

## Where this goes

Add a `Lab_10/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_10"`.

## What is in this folder

- `data/sequences.fasta` — the FASTA whose composition you summarize.
- `composition.py` — **the template you complete** (fill the NumPy `# TODO`s).
- `expected_output.txt` — what your finished program should print.
- `Lab_10.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `composition.py` so that, given a FASTA file, it prints the **count of each base** (A, C, G, T) across all sequences and the overall **GC fraction**, using NumPy operations on an array of the bases.

Run it from the terminal:

```bash
python3 composition.py data/sequences.fasta
```

Your output should match `expected_output.txt`:

```
A: 2
C: 6
G: 6
T: 2
GC fraction: 0.75
```

## Tips

- `arr = np.array(list_of_bases)` gives an array you can compare elementwise.
- `np.sum(arr == 'A')` counts the A's (wrap in `int(...)` for a clean print).
- `np.isin(arr, ['G','C']).mean()` is the GC fraction in one vectorized call.
- The `read_bases` helper is provided — you only fill in the NumPy parts.

## Stretch goals (optional)

- Report the composition as **percentages**.
- Use `np.unique(arr, return_counts=True)` to count all bases at once.
- Flag any non-ACGT characters (e.g. `N`).

## How to submit

- Keep your work in your **private repo**, in the `Lab_10/` subdirectory.
- **On Canvas:** compress the `Lab_10/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Do you use vectorized NumPy operations rather than a per-base Python loop? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt`? |
| **Code Efficiency or Optimization** (SLO 2) | Is the counting done with array operations (efficient), not manual iteration? |
| **Documentation** (SLO 3) | Is the code readable, with the NumPy steps clear? |

**How to earn points**

- **Exemplary / Proficient:** base counts and GC fraction are computed with vectorized NumPy operations and match the expected output.

**How to lose points**

- **Needs Improvement:** a per-base Python loop is used where a vectorized operation was asked for, or a count is wrong.
- **Unsatisfactory:** the script does not run, or the composition is largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


