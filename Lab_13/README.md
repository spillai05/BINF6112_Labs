# Lab 13 — GenBank and Nexus with Biopython

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Nov 12, 2026 · Mini-Project 13 · in-person, 5:30–6:45 PM**

Biopython reads the rich formats bioinformatics runs on. In this lab you use it to summarize a GenBank record (its organism and coding features) and to count the taxa in a phylogenetic tree stored in Nexus format — two everyday parsing jobs, no hand-rolled parser.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 25: Biopython II).

## Where this goes

Add a `Lab_13/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_13"`.

## What is in this folder

- `data/sample.gb` — a GenBank record with two genes and two CDS features.
- `data/tree.nex` — a phylogenetic tree in Nexus format (4 taxa).
- `gb_summary.py` — **the template you complete** (fill the Biopython `# TODO`s).
- `expected_output.txt` — what your finished program should print.
- `Lab_13.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `gb_summary.py` so that it prints:

1. the **organism** of a GenBank record,
2. the number of **CDS features** in it, and
3. the number of **taxa** in a Nexus tree.

Use `Bio.SeqIO` for the GenBank file and `Bio.Phylo` for the Nexus tree.

Run it from the terminal:

```bash
python3 gb_summary.py data/sample.gb data/tree.nex
```

Your output should match `expected_output.txt`:

```
organism: Escherichia coli
CDS features: 2
tree taxa: 4
```

## Tips

- `record = SeqIO.read(path, 'genbank')` reads a single GenBank record.
- `record.annotations['organism']` gives the organism; `record.features` is a list with a `.type` for each (filter to `'CDS'`).
- `Phylo.read(path, 'nexus')` reads the tree; `tree.count_terminals()` counts tips.
- If Biopython is missing (e.g. in Colab), run `pip install biopython` first.

## Stretch goals (optional)

- List the **gene names** of the CDS features (`feature.qualifiers['gene']`).
- Print the **length** of the GenBank sequence.
- Print the tip names of the tree (`[t.name for t in tree.get_terminals()]`).

## How to submit

- Keep your work in your **private repo**, in the `Lab_13/` subdirectory.
- **On Canvas:** compress the `Lab_13/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Problem-Solving Approach** (SLO 1) | Do you use the right Biopython entry points (SeqIO.read, feature.type, Phylo.read)? |
| **Correctness or Functionality** (SLO 2) | Does it run and match `expected_output.txt`? |
| **Code/Pseudocode Quality** (SLO 1) | Is the code clean, using the library rather than a hand-written parser? |
| **Documentation** (SLO 3) | Is it clear which library handles which format? |

**How to earn points**

- **Exemplary / Proficient:** the GenBank organism and CDS count are correct, the Nexus taxa count is correct, and you used Biopython rather than parsing the formats by hand.

**How to lose points**

- **Needs Improvement:** a field is read incorrectly (e.g. counting all features instead of CDS), or the wrong parser/format string is used.
- **Unsatisfactory:** the script does not run, or the results are largely incorrect.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


