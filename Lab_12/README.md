# Lab 12: Filtering BLAST results with pandas

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Sequence similarity results and tabular data processing

## Overview

BLAST reports local sequence similarities between query and subject sequences. This exercise reads a tab-separated table, counts hits below an E-value threshold, applies a percent-identity threshold, and selects the lowest-E-value hit for each query.

## Contents

- `blast_filter.py`: pandas-based BLAST filter.
- `data/blast.tsv`: sample tab-separated BLAST results.
- `expected_output.txt`: reference standard-output text.
- `best_hits.csv`: example generated result included in the folder.
- `ai_use_disclosure (1).txt`: AI-use disclosure record.

## Requirements

Python 3.10 or later and pandas. Install with `python3 -m pip install pandas`.

## Run

From this directory:

```bash
`python3 blast_filter.py data/blast.tsv`
```

## Expected output

```text
significant hits: 2
q1 -> hitA
q2 -> hitC
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

The input columns are query, subject, E-value, and percent identity. A hit is counted as significant when E-value < 1e-5. The best-hit table is then restricted to percent identity >= 80, sorted by E-value, and grouped by query to select the lowest-E-value hit. The script writes `best_hits.csv` and reports the distinct-query count to standard error.

## Optional extensions and additional tests

- Change thresholds and compare the selected hits.
- Export additional summary columns.
- Report the number of distinct queries with at least one significant hit.

## Data, reproducibility, and limitations

The data included in this folder: **blast.tsv**.

The printed significant-hit count is calculated before the percent-identity filter; best hits are selected after both filters. E-values depend on the original search database and settings. The included table is a teaching example, not a complete homology assessment.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
