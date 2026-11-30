# Lab 03: Counting features in a GFF3 annotation

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Genome annotations, text parsing, and counters

## Overview

GFF3 is a tab-delimited format for genomic features such as genes, transcripts, exons, and coding sequences. Each feature row has nine columns, and column 3 identifies the feature type. This script counts each feature type and reports the totals in sorted order.

## Contents

- `gff_count.py`: GFF3 feature-counting script.
- `data/annotations.gff3`: sample annotation.
- `expected_output.txt`: reference output.

## Requirements

Python 3.10 or later. Uses the standard library, including `collections.Counter`.

## Run

From this directory:

```bash
`python3 gff_count.py data/annotations.gff3`
```

## Expected output

```text
CDS\t2
exon\t3
gene\t2
mRNA\t2
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Skips blank lines and comment lines beginning with #, splits each remaining row on tabs, reads the feature type from zero-based index 2, and increments a counter. Feature types are printed alphabetically.

## Optional extensions and additional tests

- Report the total number of features.
- Calculate the longest feature of each type from its start and end coordinates.
- Count features by chromosome.

## Data, reproducibility, and limitations

The data included in this folder: **annotations.gff3**.

The parser expects tab-separated GFF3 rows and uses the third field as the feature type. The sample annotation is provided for reproducible testing.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
