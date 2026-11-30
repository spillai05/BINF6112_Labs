# Lab 01: FASTA statistics with Bash

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Shell scripting and command-line text processing

## Overview

FASTA stores biological sequences as records whose header lines begin with >. This exercise uses standard shell tools to report the number of records, total sequence length, G/C base count, and sequence identifiers. These are common first-pass checks before downstream sequence analysis.

## Contents

- `fasta_stats.sh`: Bash summary script.
- `data/sample.fasta`: sample nucleotide FASTA.
- `expected_output.txt`: reference output.

## Requirements

Bash and standard Unix utilities: `grep`, `tr`, `wc`, and `sed`. On Windows, use WSL.

## Run

From this directory:

```bash
`bash fasta_stats.sh data/sample.fasta`
```

## Expected output

```text
sequences: 4
total bases: 70
GC bases: 36
sequence IDs:
seq1 Homo sapiens example
seq2 Mus musculus example
seq3 partial
seq4 short
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Counts header lines, removes headers and newline characters before measuring sequence length, retains G/C characters case-insensitively, and prints headers without the leading >.

## Optional extensions and additional tests

- Calculate GC percentage or fraction.
- Handle missing input files with an error on standard error and a non-zero exit status.
- Make the script executable and run it directly.

## Data, reproducibility, and limitations

The data included in this folder: **sample.fasta**.

The bundled FASTA is a small reproducible example. The script counts sequence characters and does not validate biological alphabet conventions.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
