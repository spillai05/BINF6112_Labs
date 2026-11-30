# Lab 11: Alignment conservation with NumPy

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Multiple sequence alignments and NumPy axis operations

## Overview

A multiple sequence alignment arranges homologous sequence positions into columns. This exercise reads a relaxed PHYLIP alignment into a NumPy matrix and identifies columns that are fully conserved or variable.

## Contents

- `conservation.py`: PHYLIP reader and conservation calculation.
- `data/alignment.phy`: sample relaxed PHYLIP alignment.
- `expected_output.txt`: reference output.

## Requirements

Python 3.10 or later and NumPy. Install with `python3 -m pip install numpy`.

## Run

From this directory:

```bash
`python3 conservation.py data/alignment.phy`
```

## Expected output

```text
alignment: 4 sequences x 8 columns
fully conserved columns: 7
variable columns (1-based): [8]
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Rows represent sequences and columns represent aligned positions. The script compares each column with the corresponding character in the first sequence and calculates the fraction of matching rows using `axis=0`. A fully conserved column has a fraction of 1.0. Variable positions are reported using 1-based indexing.

## Optional extensions and additional tests

- Report the consensus character in each column.
- Calculate conservation relative to the most common character in each column.
- Define how gap characters should be handled.

## Data, reproducibility, and limitations

The data included in this folder: **alignment.phy**.

In this implementation, a column is fully conserved when every sequence matches the first sequence at that position. The bundled alignment is a small reproducible example.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
