# Lab 10: Nucleotide composition with NumPy

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** NumPy arrays, sequence composition, and input validation

## Overview

This exercise calculates A, C, G, and T counts and the overall GC fraction across sequences in a FASTA file. The parser converts RNA U to DNA T, checks identifiers and IUPAC symbols, and excludes ambiguous symbols from the four-base composition calculation.

## Contents

- `composition.py`: FASTA reader, validation, and NumPy calculations.
- `data/sequences.fasta`: primary sample FASTA.
- Additional FASTA files test duplicate IDs, empty records, missing headers, invalid characters, gaps, protein sequences, and other edge cases.
- `expected_output.txt`: reference output.
- `ai_disclosure_statement.txt`: AI-use disclosure record.

## Requirements

Python 3.10 or later and NumPy. Install with `python3 -m pip install numpy`.

## Run

From this directory:

```bash
`python3 composition.py --input data/sequences.fasta` or `python3 composition.py -i data/sequences.fasta`
```

## Expected output

```text
A: 2
C: 6
G: 6
T: 2
GC fraction: 0.75
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Reads sequence characters while skipping FASTA headers, converts U to T, validates IUPAC symbols and duplicate identifiers, and builds a NumPy array. It then filters to A/C/G/T and uses vectorized comparisons to calculate base counts and GC fraction.

## Optional extensions and additional tests

Use the additional FASTA files in `data/` to test duplicate IDs, empty sequences, missing headers, invalid characters, gaps, protein sequences, and malformed records. Try reporting composition as percentages or using `numpy.unique`.

## Data, reproducibility, and limitations

The data included in this folder: **sequences.fasta and edge-case FASTA files**.

Ambiguous IUPAC symbols are excluded from the A/C/G/T counts and GC fraction; the program warns when such symbols are excluded. The denominator is therefore the number of valid A/C/G/T bases, not the total number of characters in the input.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
