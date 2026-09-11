# Lab 02 — FASTQ Read Quality Control

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Aug 27, 2026 · Mini-Project 02 · in-person, 5:30–6:45 PM**

Before any analysis, you check the raw reads. In this lab you write a small Python script that reports basic quality-control numbers for a FASTQ file — read count, mean read length, and mean base quality — and you version it with Git as you go.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 04: Git \& GitHub II).

## Where this goes

Add a `Lab_02/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_02"`.

## What is in this folder

- `data/reads.fastq` — the FASTQ file to analyze (four lines per read).
- `fastq_qc.py` — **the template you complete** (has `# TODO` lines).
- `expected_output.txt` — what your finished program should print.
- `Lab_02.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `fastq_qc.py` so that, given a FASTQ file, it prints:

1. the **number of reads**,
2. the **mean read length**, and
3. the **mean Phred quality** across all bases.

A FASTQ record is four lines: `@id`, the sequence, a `+` line, and the quality string. A Phred score is `ord(char) - 33`.

Run it from the terminal:

```bash
python3 fastq_qc.py data/reads.fastq
```

Your output should match `expected_output.txt`:

```
reads: 4
mean read length: 6.0
mean quality (Phred): 23.33
```

## Tips

- Read records four lines at a time; stop when the header line is empty.
- `sum(ord(c) - 33 for c in qual)` gives the total Phred score of a quality string.
- Keep running totals, then divide at the end. Test on `data/reads.fastq` first.
- Commit after each working piece: `git add -A && git commit -m "..."`.

## Stretch goals (optional)

- Also report the **minimum** and **maximum** read length.
- Warn (to stderr) about any read whose sequence and quality lengths differ.
- Make a `git` branch, add a feature there, and merge it back into `main`.

## How to submit

- Keep your work in your **private repo**, in the `Lab_02/` subdirectory.
- **On Canvas:** compress the `Lab_02/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Do you read FASTQ four lines per record and decode Phred scores correctly (ord - 33)? |
| **Correctness or Functionality** (SLO 2) | Does it run from the terminal and match `expected_output.txt`? |
| **Code/Pseudocode Quality** (SLO 1) | Is the script readable, with clear accumulation and a single final report? |
| **Documentation** (SLO 3) | Are the non-obvious steps (Phred decoding) briefly commented? |

**How to earn points**

- **Exemplary / Proficient:** the script runs, output matches the expected values, records are parsed four lines at a time, and Phred scores are decoded correctly. Committing your work as you go is part of good practice this week.

**How to lose points**

- **Needs Improvement:** a statistic is wrong (e.g. Phred not decoded, or length averaged incorrectly), or the record parsing is fragile.
- **Unsatisfactory:** the script does not run from the terminal, or the output is largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.

> This lab pairs with Git week: incremental commits and a clean history are part of the expected workflow, even though the rubric scores the code itself.
