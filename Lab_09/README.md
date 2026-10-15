# Lab 09 — Testing a Newick Tree Tip-Counter

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Oct 15, 2026 · Mini-Project 09 · in-person, 5:30–6:45 PM**

Phylogenetic trees arrive as Newick strings, and a basic question is how many tips (taxa) a tree has. The provided `count_tips` function has a **bug**. In this lab you write tests that expose it, then fix the function — the test-driven habit that catches errors before they reach a result.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 17: Unit Testing).

## Where this goes

Add a `Lab_09/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_09"`.

## What is in this folder

- `data/tree.nwk` — an example Newick tree (4 tips).
- `tree_tools.py` — **the buggy module to fix** (`count_tips`).
- `test_tree.py` — **the test template you complete** (write the assertions).
- `expected_output.txt` — what your finished program should print.
- `Lab_09.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

The `tree_tools.count_tips` function is supposed to count the tips of a Newick tree, but it is wrong. Your job:

1. Complete the tests in `test_tree.py` (assert the known tip counts).
2. Run them — they will **fail**.
3. Find and **fix the bug** in `tree_tools.py` so the tests pass.

For example, `((A,B),(C,D));` has 4 tips and `(A,(B,C));` has 3.

Run it from the terminal:

```bash
python3 test_tree.py
```

Your output should match `expected_output.txt`:

```
all tests passed
```

## Tips

- Run `python3 test_tree.py` (or `pytest -q`) to see the failing assertions.
- The bug is an **off-by-one**: think about how tips relate to commas and parentheses.
- A robust `count_tips` strips `(`, `)`, and `;`, splits on `,`, and counts non-empty labels.
- Add a test for a tree you make up, to be sure your fix generalizes.

## Stretch goals (optional)

- Add a test for a single-tip tree `A;` (should be 1).
- Add a `tip_labels(newick)` function returning the sorted list of tip names, and test it.
- Try `pytest` and read its output; add a test that a malformed tree raises.

## How to submit

- Keep your work in your **private repo**, in the `Lab_09/` subdirectory.
- **On Canvas:** compress the `Lab_09/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Error Handling or Testing** (SLO 3) | Are meaningful tests written that actually exercise `count_tips` and its edge cases? |
| **Correctness or Functionality** (SLO 2) | Is the bug found and fixed so all tests pass? |
| **Problem-Solving Approach** (SLO 1) | Did testing lead you to the real cause (an off-by-one), not a patch that hides it? |
| **Documentation** (SLO 3) | Are the tests readable and the fix clear? |

**How to earn points**

- **Exemplary / Proficient:** the tests are complete and meaningful, they reveal the bug, and your fix makes them all pass (`all tests passed`).

**How to lose points**

- **Needs Improvement:** tests are trivial or only cover the passing case, or the 'fix' special-cases the test inputs rather than correcting the logic.
- **Unsatisfactory:** no working tests, or the bug is not fixed.
- **Fail:** nothing is delivered, or the submission does not match the assignment.


