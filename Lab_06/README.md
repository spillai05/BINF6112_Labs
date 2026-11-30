# Lab 06: Filtering a gene table with comprehensions

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** CSV processing, comprehensions, and gene-level summaries

## Overview

This exercise reads a CSV table containing gene names, sequence lengths, and GC-content values. It selects genes with GC content greater than 0.5, sorts their names, and calculates their mean length. GC content is supplied in the table rather than calculated from raw sequences.

## Contents

- `gene_filter.py`: CSV filtering and summary script.
- `data/genes.csv`: sample table with `gene`, `length`, and `gc` columns.
- `expected_output.txt`: reference output.
- `ai_use_disclosure.txt`: AI-use disclosure record.

## Requirements

Python 3.10 or later. Uses the standard library (`csv`, `os`, and `sys`).

## Run

From this directory:

```bash
`python3 gene_filter.py data/genes.csv`
```

## Expected output

```text
GC-rich genes: BRCA1, EGFR, TP53
mean length of GC-rich genes: 4825.33
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Reads the table with `csv.DictReader`, converts numeric values to appropriate types, filters rows where `gc > 0.5`, sorts the selected gene names, and calculates their mean length using comprehensions.

## Optional extensions and additional tests

- List genes with GC content at or below 0.5.
- Write selected rows to a new CSV.
- Sort selected genes by length instead of name.

## Data, reproducibility, and limitations

The data included in this folder: **genes.csv**.

The script checks for a valid path, required columns, and data rows. Numeric fields must contain valid numeric values. The AI-use disclosure file records assistance associated with the script.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
