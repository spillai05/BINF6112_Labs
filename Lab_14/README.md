# Lab 14 — A Volcano Plot with Matplotlib

**BINF 6112 / BINF 8112 — Programming II · Fall 2026**
**Thu, Nov 19, 2026 · Mini-Project 14 · in-person, 5:30–6:45 PM**

A figure is how an analysis speaks. In this capstone lab you read a differential-expression table and produce a labeled volcano plot, coloring the significant genes and saving the figure as a PNG — the whole data-to-figure pipeline in one short script.

This is designed to take **about 30 minutes**, done **in person** during the lab
session, using this week's material (Class 27: Matplotlib \& the Capstone).

## Where this goes

Add a `Lab_14/` subdirectory to your **private** GitHub/GitLab lab repository (created
in Lab 01) and work there. **Windows users: work inside WSL.** Commit as you go:
`git add -A && git commit -m "Lab_14"`.

## What is in this folder

- `data/expression.csv` — the expression table (gene, log2fc, neglog10p, padj).
- `volcano.py` — **the template you complete** (finish the plotting `# TODO`s).
- `expected_output.txt` — what your finished program should print.
- `Lab_14.pdf` — the slides used to introduce the activity.
- `README.md` — this file.

## The task

Complete `volcano.py` so that, given the expression table, it:

1. colors the **significant genes** (padj < 0.05) differently from the rest,
2. **labels the axes** (x = log2 fold change, y = -log10(p)),
3. **saves** the figure as `volcano.png`, and
4. prints how many genes were significant.

Run it from the terminal:

```bash
python3 volcano.py data/expression.csv
```

Your output should match `expected_output.txt`:

```
significant genes: 2
saved volcano.png
```

## Tips

- A boolean mask `sig = df['padj'] < 0.05` selects the significant genes; `~sig` selects the rest.
- Two `ax.scatter(...)` calls (grey for ns, crimson for significant) make the coloring.
- Always label axes: `ax.set_xlabel(...)`, `ax.set_ylabel(...)`.
- `fig.savefig('volcano.png', dpi=150)` writes the file; open it to check your work.

## Stretch goals (optional)

- Add a **title** and a horizontal line at the significance threshold.
- Label the most significant gene with `ax.annotate`.
- Save at 300 dpi and try a colorblind-friendly palette.

## How to submit

- Keep your work in your **private repo**, in the `Lab_14/` subdirectory.
- **On Canvas:** compress the `Lab_14/` directory as a `.zip` and upload it.
- Keep your repository — you may be asked to show your GitLab/GitHub work at the end of
  the term to help with your final grade.

## How this lab is graded

Grading uses the **course rubric** (`Private_Documents/rubrics.xlsx`). Each criterion is
scored **Exemplary (4) · Proficient (3) · Needs Improvement (2) · Unsatisfactory (1) · Fail (0)**. This lab is assessed on the criteria below; the others are marked
N/A and do not count toward this lab's percentage.

| Criterion (SLO) | What is being observed here |
| --- | --- |
| **Correctness or Functionality** (SLO 2) | Does it run, save `volcano.png`, and report the right number of significant genes? |
| **Code/Pseudocode Quality** (SLO 1) | Is the plotting code clean (masks, two scatter calls, labels)? |
| **Documentation** (SLO 3) | Are the axes labeled and a legend present (an honest, readable figure)? |
| **Problem-Solving Approach** (SLO 1) | Is the significant/non-significant split done with a boolean mask? |

**How to earn points**

- **Exemplary / Proficient:** the script runs, colors significant genes correctly, labels both axes, saves the PNG, and reports the right count. A clear, honest figure earns the Documentation criterion.

**How to lose points**

- **Needs Improvement:** axes are unlabeled, the significance split is wrong, or the figure is not saved.
- **Unsatisfactory:** the script does not run, or no figure is produced.
- **Fail:** nothing is delivered, or the submission does not match the assignment.

> The student's deliverable includes `volcano.png`. Open it: significant points should stand out and both axes should be labeled.
