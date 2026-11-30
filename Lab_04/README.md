# Lab 04: Summarizing variants in a VCF file

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Variant Call Format, Python parsing, and validation

## Overview

VCF is a tab-delimited format for representing genetic variants relative to a reference sequence. This script classifies records as SNPs or indels and reports counts by variant class and chromosome. In this exercise, a record is classified as a SNP when both REF and ALT are one character long; all other allele-length combinations are grouped as indels.

## Contents

- `vcf_summary.py`: VCF parser, classifier, and self-test.
- `data/variants.vcf`: sample variant file.
- `expected_output.txt`: reference output.

## Requirements

Python 3.10 or later. Uses Python standard-library functionality.

## Run

From this directory:

```bash
`python3 vcf_summary.py data/variants.vcf`
```

## Expected output

```text
SNPs: 3
indels: 2
variants per chromosome:
  chr1\t3
  chr2\t2
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

Skips VCF header lines, reads CHROM, REF, and ALT from columns 1, 4, and 5, applies the exercise's allele-length rule, and counts variants by chromosome. The `test_classify` function exercises substitutions, insertions, deletions, and edge cases.

## Optional extensions and additional tests

- Separate transitions from transversions among SNPs.
- Calculate mean QUAL.
- Export the summary as CSV.

## Data, reproducibility, and limitations

The data included in this folder: **variants.vcf**.

This is a simplified teaching classification, not a complete VCF variant ontology or clinical interpretation pipeline. The source includes an AI-use disclosure; keep it accurate when making further AI-assisted changes.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so the relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
