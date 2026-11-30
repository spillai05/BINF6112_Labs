# Lab 05: Refactoring a BED interval summary script

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Code quality, type hints, and genomic coordinates

## Overview

BED files describe genomic intervals using chromosome, start, and end coordinates. BED coordinates are zero-based and half-open, so interval length is calculated as `end - start`. This exercise focuses on improving the structure and readability of an existing script while preserving its output.

## Contents

- `bed_summary.py`: interval-summary script.
- `data/regions.bed`: sample BED input.
- `expected_output.txt`: reference output.
- `SP_Lab05_AI_Disclosure.txt`: AI-use disclosure record.

## Requirements

Python 3.10 or later. Uses the Python standard library.

## Run

From this directory:

```bash
`python3 bed_summary.py data/regions.bed`
```

## Expected output

```text
intervals: 4
total covered bp: 1750
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Reads each non-empty BED row, parses start and end coordinates, calculates interval length as end minus start, and accumulates interval count and total covered base pairs. The refactoring focus is descriptive names, type hints, small functions, a module docstring, and clear comments.

## Optional extensions and additional tests

- Handle a missing file with a clear error and non-zero exit status.
- Report mean interval length.
- Add concise docstrings to each function.

## Data, reproducibility, and limitations

The data included in this folder: **regions.bed**.

The included BED file is a small test dataset. The separate disclosure file documents AI assistance associated with this code; update it if further AI-assisted edits are made.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
