# Lab 02: FASTQ read quality control

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Python file handling and FASTQ parsing

## Overview

FASTQ stores sequencing reads as four-line records: identifier, sequence, separator, and quality string. This script reports read count, mean read length, and mean base quality. It interprets quality characters using Phred+33 encoding, where each score is `ord(character) - 33`.

## Contents

- `fastq_qc.py`: FASTQ quality-summary script.
- `data/reads.fastq`: sample FASTQ file.
- `expected_output.txt`: reference output.

## Requirements

Python 3.10 or later. Uses the Python standard library only.

## Run

From this directory:

```bash
`python3 fastq_qc.py data/reads.fastq`
```

## Expected output

```text
reads: 4
mean read length: 6.0
mean quality (Phred): 23.33
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Reads four lines per record and accumulates record count, sequence length, total decoded quality, and quality-character count. It then calculates mean read length and mean per-base Phred quality.

## Optional extensions and additional tests

- Report minimum and maximum read lengths.
- Warn if sequence and quality strings have different lengths.
- Track the work in a feature branch and merge it with Git.

## Data, reproducibility, and limitations

The data included in this folder: **reads.fastq**.

The calculation assumes four-line FASTQ records and Phred+33 quality encoding. The included file is an instructional test case, not a representative sequencing dataset.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
