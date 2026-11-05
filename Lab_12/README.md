# Lab 12 — Filtering BLAST Results with pandas

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Nov 5, 2026 · Mini-Project 12 · in-person, 5:30–6:45 PM**

BLAST searches produce tabular output, and you routinely filter it down to the significant, best hits. In this lab you use pandas to read a BLAST table, keep the significant hits, and report the best hit per query.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 23: pandas II).

## Where this goes

Add a `Lab_12/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_12"`.

## What is in this folder

- `data/blast.tsv` — tab-separated BLAST hits (query, subject, evalue, pident).
- `blast_filter.py` — **the template you complete** (fill the pandas `# TODO`s).
- `expected_output.txt` — what your finished program should print.
- `Lab_12.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `blast_filter.py` so that, given a BLAST tabular file (columns: query, subject, evalue, pident), it prints the **number of significant hits** (E-value < 1e-5) and the **best hit per query** (the one with the lowest E-value).

Run it from the terminal:

```bash
python3 blast_filter.py data/blast.tsv
```

Your output should match `expected_output.txt`:

```
significant hits: 2
q1 -> hitA
q2 -> hitC
```

## Tips

- `pd.read_csv(path, sep='\t', names=cols)` reads a headerless TSV.
- Filter with a boolean mask: `hits[hits['evalue'] < 1e-5]`.
- Best hit per query: `sig.sort_values('evalue').groupby('query').first()`.
- A lower E-value is more significant.

## Stretch goals (optional)

- Also require **percent identity** ≥ 80.
- Write the best hits to a new CSV with `to_csv`.
- Report how many distinct queries had at least one significant hit.

## How to submit

- Keep your work in your **private repo**, in the `Lab_12/` subdirectory.
- **On Canvas:** compress the `Lab_12/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt` (significant count and best hits)? |
| **Problem-Solving Approach** (SLO 1) | Is filtering + sort + groupby used correctly to get the best hit per query? |
| **Code/Pseudocode Quality** (SLO 1) | Is the pandas pipeline clean and readable? |
| **Documentation** (SLO 3) | Are the steps clear (what the filter and groupby do)? |

**How to earn points**

- **Exemplary / Proficient:** the table is read with the right separator and columns, significant hits are filtered, and the best hit per query is found via sort + groupby, matching the expected output.

**How to lose points**

- **Needs Improvement:** the E-value threshold is applied incorrectly, or the best hit per query is not taken (e.g. first row rather than lowest E-value).
- **Unsatisfactory:** the script does not run, or the results are largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


