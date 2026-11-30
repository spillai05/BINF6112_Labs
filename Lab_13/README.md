# Lab 13: Reading GenBank and Nexus files with Biopython

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Biopython, sequence annotation, and phylogenetics

## Overview

This exercise uses Biopython to read a GenBank record and a Nexus phylogenetic tree. It reports the organism name, number of coding sequence (CDS) features, and number of terminal taxa in the tree.

## Contents

- `gb_summary.py`: GenBank and Nexus summary script.
- `data/sample.gb`: sample GenBank record.
- `data/tree.nex`: sample Nexus tree.
- `expected_output.txt`: reference standard-output text.
- `ai_usage_disclosure.txt`: AI-use disclosure record.

## Requirements

Python 3.10 or later and Biopython. Install with `python3 -m pip install biopython`.

## Run

From this directory:

```bash
`python3 gb_summary.py data/sample.gb data/tree.nex`
```

## Expected output

```text
organism: Escherichia coli
CDS features: 2
tree taxa: 4
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

`Bio.SeqIO.read` reads the GenBank record. The organism is taken from its annotations and CDS features are selected by feature type. `Bio.Phylo.read` loads the Nexus tree, and `count_terminals()` counts its terminal taxa. Additional gene names, sequence length, and tip names are written to standard error.

## Optional extensions and additional tests

- List gene names associated with CDS features.
- Report the GenBank sequence length.
- Print the names of terminal taxa.

## Data, reproducibility, and limitations

The data included in this folder: **sample.gb and tree.nex**.

The script expects one GenBank record and one Nexus tree. Biopython performs the format parsing; this exercise does not implement custom parsers. The disclosure file records AI assistance associated with the script.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
