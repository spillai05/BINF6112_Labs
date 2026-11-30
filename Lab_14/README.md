# Lab 14: Creating a differential-expression volcano plot

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Differential-expression tables and scientific visualization

## Overview

A volcano plot displays log2 fold change against a transformed p-value to help explore differential-expression results. This script reads a CSV table, distinguishes significant genes using adjusted p-values, labels the axes, saves a PNG figure, and prints the number of significant genes.

## Contents

- `volcano.py`: pandas and Matplotlib plotting script.
- `data/expression.csv`: sample differential-expression table.
- `expected_output.txt`: reference terminal output.
- `volcano.png`: example plot included in the repository.

## Requirements

Python 3.10 or later, pandas, and Matplotlib. Install with `python3 -m pip install pandas matplotlib`.

## Run

From this directory:

```bash
`python3 volcano.py data/expression.csv`
```

## Expected output

```text
significant genes: 2
saved volcano.png
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

The x-axis uses `log2fc` and the y-axis uses the supplied `neglog10p` column. Genes are classified as significant when `padj < 0.05`. The plot separates significant and non-significant points, labels both axes, adds a legend and a horizontal reference at approximately -log10(0.05) = 1.301, and saves `volcano.png` at 300 dpi.

## Optional extensions and additional tests

- Annotate selected genes.
- Try colorblind-friendly palettes.
- Adjust figure resolution or add other statistical reference lines.

## Data, reproducibility, and limitations

The data included in this folder: **expression.csv**.

The significance classification uses adjusted p-values (`padj`), while the plotted y-coordinate is the supplied `neglog10p` column. A volcano plot is a visualization aid and should be interpreted with study design, effect size, multiple-testing correction, and biological context.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
