# Lab 03 — Counting Features in a GFF3 Annotation

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Sep 3, 2026 · Mini-Project 03 · in-person, 5:30–6:45 PM**

Genome annotations arrive as GFF3 files, and a first question is always "what is in here?" In this lab you translate a short pseudocode plan into a Python script that counts how many features of each type (gene, mRNA, exon, CDS) an annotation contains.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 06: Pseudocode \& Flowcharts).

## Where this goes

Add a `Lab_03/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_03"`.

## What is in this folder

- `data/annotations.gff3` — the GFF3 annotation to summarize.
- `gff_count.py` — **the template you complete**, containing the pseudocode and `# TODO` lines.
- `expected_output.txt` — what your finished program should print.
- `Lab_03.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

A GFF3 file has one feature per line, tab-separated; column 3 is the feature type. Following the pseudocode in the template, complete `gff_count.py` so it prints each **feature type and its count**, sorted, one per line.

```
pseudocode:
  count = empty counter
  for each non-comment line:
      type = column 3 (index 2)
      count[type] += 1
  print each type and count, sorted
```

Run it from the terminal:

```bash
python3 gff_count.py data/annotations.gff3
```

Your output should match `expected_output.txt`:

```
CDS	2
exon	3
gene	2
mRNA	2
```

## Tips

- Lines starting with `#` are comments — skip them (and blank lines).
- `line.rstrip('\n').split('\t')` splits a GFF row into its 9 columns.
- `collections.Counter` makes counting one line: `counts[type] += 1`.
- Translate the pseudocode literally, one step at a time (Class 06).

## Stretch goals (optional)

- Also report the **total number of features**.
- Report the **longest feature** of each type (end − start + 1, columns 4–5).
- Count features per **chromosome** (column 1) as well.

## How to submit

- Keep your work in your **private repo**, in the `Lab_03/` subdirectory.
- **On Canvas:** compress the `Lab_03/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Does your code follow the pseudocode plan and pick the correct column (index 2)? |
| **Code/Pseudocode Quality** (SLO 1) | Is the translation from pseudocode to code clean and faithful? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt` (counts and sorting)? |
| **Documentation** (SLO 3) | Are the parsing steps briefly commented? |

**How to earn points**

- **Exemplary / Proficient:** the script faithfully implements the pseudocode, skips comment lines, uses the correct column, and prints the sorted counts matching the expected output.

**How to lose points**

- **Needs Improvement:** the wrong column is used, comment lines are not skipped, or the output is not sorted as specified.
- **Unsatisfactory:** the script does not run, or counts are largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


