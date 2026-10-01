# Lab 07 — A SequenceRecord Class for FASTA

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Oct 1, 2026 · Mini-Project 07 · in-person, 5:30–6:45 PM**

Bundling a sequence with the operations on it is what objects are for. In this lab you complete a `SequenceRecord` class and use it to parse a FASTA file and report each record's length and GC content — a reusable building block you will extend later.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 14: OOP I (Classes)).

## Where this goes

Add a `Lab_07/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_07"`.

## What is in this folder

- `data/sequences.fasta` — the multi-FASTA to parse.
- `seqrecord.py` — **the template you complete** (finish the `SequenceRecord` class).
- `expected_output.txt` — what your finished program should print.
- `Lab_07.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

The FASTA parser is provided. Complete the **`SequenceRecord`** class so it:

- stores an `identifier` and an uppercased `seq` in `__init__`,
- supports `len(record)` via `__len__`, and
- computes `gc_content()` as the fraction of G or C bases.

The program then prints, for each record, `id`, length, and GC content (tab-separated).

Run it from the terminal:

```bash
python3 seqrecord.py data/sequences.fasta
```

Your output should match `expected_output.txt`:

```
seq1	8	0.75
seq2	6	0.00
seq3	8	1.00
```

## Tips

- `__init__(self, identifier, seq)` sets `self.identifier` and `self.seq` (uppercase it with `seq.upper()`).
- `__len__(self)` makes `len(record)` work.
- `gc_content` uses `sum(b in 'GC' for b in self.seq) / len(self.seq)`.
- The parser already builds the records — you only fill in the class body.

## Stretch goals (optional)

- Add a `__repr__` so printing a record is informative.
- Add an `at_content()` method.
- Raise a `ValueError` for bases outside `ACGT`.

## How to submit

- Keep your work in your **private repo**, in the `Lab_07/` subdirectory.
- **On Canvas:** compress the `Lab_07/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Code/Pseudocode Quality** (SLO 1) | Is the class well-formed (correct `__init__`, `self` usage, methods)? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt`? |
| **Problem-Solving Approach** (SLO 1) | Are `__len__` and `gc_content` implemented as intended? |
| **Documentation** (SLO 3) | Is the class readable, with clear method bodies? |

**How to earn points**

- **Exemplary / Proficient:** the class stores its state correctly, `len()` and `gc_content()` work, and the per-record output matches the expected values.

**How to lose points**

- **Needs Improvement:** a method is off (e.g. GC not a fraction, sequence not uppercased) or `self` is misused.
- **Unsatisfactory:** the class does not work or the program does not run.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


