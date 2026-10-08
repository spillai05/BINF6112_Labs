# Lab 08 — A pdb_tools Module for Protein Structures

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Oct 8, 2026 · Mini-Project 08 · in-person, 5:30–6:45 PM**

Structural data comes as PDB files. In this lab you build a small, reusable **module** (`pdb_tools`) that summarizes a structure — how many atoms, chains, and residues — and a `main.py` that uses it. Organizing code into a module is the point.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 16: Modules \& Packages).

## Where this goes

Add a `Lab_08/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_08"`.

## What is in this folder

- `data/structure.pdb` — a small protein structure (ATOM records).
- `pdb_tools.py` — **the module template you complete** (three functions).
- `main.py` — the driver script (given) that imports and uses `pdb_tools`.
- `expected_output.txt` — what your finished program should print.
- `Lab_08.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete the three functions in the **`pdb_tools`** module so that `main.py` reports the number of **atoms**, **chains**, and **residues** in a PDB structure.

- An `ATOM` line's fields (after `line.split()`) are: chain ID at index 4, residue number at index 5.
- `main.py` is already written and imports your module.

Run it from the terminal:

```bash
python3 main.py data/structure.pdb
```

Your output should match `expected_output.txt`:

```
atoms: 7
chains: 2
residues: 3
```

## Tips

- Reuse the provided `atom_records(path)` generator in all three functions.
- Distinct things → use a `set`: `{fields[4] for fields in atom_records(path)}`.
- A residue is identified by its `(chain, resSeq)` pair.
- Keep `pdb_tools.py` and `main.py` in the same folder so the import works.

## Stretch goals (optional)

- Add a `residue_names(path)` function returning the set of 3-letter residue names.
- Parse by fixed columns (the real PDB way) instead of `split()`.
- Add an `if __name__ == '__main__'` self-test to `pdb_tools.py`.

## How to submit

- Keep your work in your **private repo**, in the `Lab_08/` subdirectory.
- **On Canvas:** compress the `Lab_08/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Code/Pseudocode Quality** (SLO 1) | Is the module cleanly organized, reusing the shared generator? |
| **Correctness or Functionality** (SLO 2) | Does `main.py` run and match `expected_output.txt`? |
| **Problem-Solving Approach** (SLO 1) | Are sets used correctly to count DISTINCT chains and residues? |
| **Documentation** (SLO 3) | Is the module documented (docstring, clear function names)? |

**How to earn points**

- **Exemplary / Proficient:** the three functions are correct, reuse the shared generator, and `main.py` prints the right atom/chain/residue counts.

**How to lose points**

- **Needs Improvement:** distinct counting is wrong (e.g. counts all lines instead of unique chains), or the functions duplicate parsing logic instead of reusing the generator.
- **Unsatisfactory:** the module does not import/run, or the counts are largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


