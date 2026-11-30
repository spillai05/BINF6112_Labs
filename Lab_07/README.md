# Lab 07: FASTA parsing with a SequenceRecord class

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Object-oriented programming and sequence records

## Overview

This exercise represents each FASTA record with a `SequenceRecord` object containing an identifier and sequence. The class supports Python's `len()` function and calculates GC content as the fraction of G and C bases. A FASTA reader creates an object for each record.

## Contents

- `seqrecord.py`: FASTA parser and `SequenceRecord` class.
- `data/sequences.fasta`: sample multi-record FASTA.
- `expected_output.txt`: reference output.
- `AI_DISCLOSURE.md`: AI-use disclosure record.

## Requirements

Python 3.10 or later. Uses Python standard-library modules (`sys`, `os`, and `argparse`).

## Run

From this directory:

```bash
`python3 seqrecord.py data/sequences.fasta`
```

## Expected output

```text
seq1\t8\t0.75
seq2\t6\t0.00
seq3\t8\t1.00
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

The class stores the identifier and uppercases the sequence in its initializer. `__len__` returns sequence length, and `gc_content()` returns the proportion of G/C characters. The reader checks common FASTA format and sequence-character errors.

## Optional extensions and additional tests

- Add an informative `__repr__` method.
- Add an `at_content()` method.
- Reject unsupported sequence characters with a `ValueError`.

## Data, reproducibility, and limitations

The data included in this folder: **sequences.fasta**.

GC content is reported as a fraction from 0 to 1. The reader permits the IUPAC DNA ambiguity character N in addition to A, C, G, and T. The disclosure file records AI assistance associated with the code.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
