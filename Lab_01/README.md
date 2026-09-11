# Lab 01 — FASTA Statistics from the Shell

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thursday, August 20, 2026 · Mini-Project 01 · in-person, 5:30–6:45 PM**

A colleague hands you a FASTA file and asks: *"How many sequences, and how big?"* In
this lab you write a small shell script that answers that in seconds — the kind of quick
sanity check that happens constantly in a bioinformatics lab.

This is designed to be completed in **about 30 minutes**. It is done **in person** during
the lab session. It uses this week's material (Class 02: the shell).

## Set up your lab workspace (do this once, today)

All of your labs this semester live in one place:

1. Create a **private** repository on **GitHub or GitLab** (e.g. `binf6112-labs`).
2. Clone it to your computer. **Windows users: do everything inside WSL** (the Windows
   Subsystem for Linux) so your shell matches everyone else's.
3. Make one subdirectory per lab. For today, copy this `Lab_01/` folder into your repo.
4. Commit as you work: `git add -A && git commit -m "Lab 01: FASTA stats"`.

## What is in this folder

- `fasta_stats.sh` — **the template you complete.** It has `# TODO` lines with hints.
- `data/sample.fasta` — the input file to test against.
- `expected_output.txt` — what your finished script should print for the sample file.
- `Lab_01.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `fasta_stats.sh` so that, given a FASTA file, it prints:

1. the **number of sequences**,
2. the **total number of bases** (all sequence characters),
3. the number of **G or C bases**, and
4. the list of **sequence IDs** (header lines without the leading `>`).

Run it from the terminal:

```bash
bash fasta_stats.sh data/sample.fasta
```

Your output should match `expected_output.txt`:

```
sequences: 4
total bases: 70
GC bases: 36
sequence IDs:
seq1 Homo sapiens example
seq2 Mus musculus example
seq3 partial
seq4 short
```

## Tips

You do **not** need a full program — combine small tools with pipes (Class 02):

| Need | Tool |
| --- | --- |
| count header lines | `grep -c '^>' "$FILE"` |
| everything except headers | `grep -v '^>' "$FILE"` |
| delete newlines | `tr -d '\n'` |
| count characters | `wc -c` |
| keep only G/C | `tr -cd 'GCgc'` |
| strip the leading `>` | `sed 's/^>//'` |

Build it one line at a time: run each command in the terminal on `data/sample.fasta`
first, confirm it does what you expect, then paste it into the script.

## Stretch goals (optional)

- Report the **GC fraction** as a percentage.
- Handle a **missing file** gracefully: print an error to stderr and exit non-zero.
- Make the script **executable** (`chmod u+x fasta_stats.sh`) and run it as
  `./fasta_stats.sh data/sample.fasta`.

## How to submit

- Keep your work in your **private repo**, in the `Lab_01/` subdirectory.
- **On Canvas:** compress the `Lab_01/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) ·
Fail (0)**. This lab is assessed on the criteria below; the others are marked N/A and do
not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Did you use the right shell tools for each statistic (e.g. `grep -c` for a count, `tr`/`wc` for characters) rather than a convoluted workaround? |
| **Correctness or Functionality** (SLO 2) | Does the script run from the terminal and produce output matching `expected_output.txt` on the sample file? |
| **Code/Pseudocode Quality** (SLO 1) | Is the script readable — a clear shebang, sensible variable names, one statistic per line? |
| **Documentation** (SLO 3) | Are the non-obvious commands briefly commented so a reader understands what each pipe does? |

**How to earn points**

- **Exemplary / Proficient:** the script runs from the terminal, output matches the
  expected output, each statistic uses an appropriate tool, and the code is clean and
  commented. Committing your work to your repo as you go is part of good practice.

**How to lose points**

- **Needs Improvement:** the script mostly works but has a wrong statistic, an
  awkward/over-complicated approach, unclear code, or missing comments.
- **Unsatisfactory:** the script does not run from the terminal, or the output is largely
  incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.

> Not every criterion applies to every lab. This one is about doing a common task
> **correctly, simply, and readably** from the terminal. Efficiency and formal testing
> (the other rubric criteria) are emphasized in later labs.
