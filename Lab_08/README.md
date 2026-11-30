# Lab 08: Building a Python module for PDB structures

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Python modules and protein structure files

## Overview

This exercise separates reusable protein-structure functions into `pdb_tools.py` and calls them from `main.py`. The program reports atom-record count, number of distinct chains, and number of distinct residues in a PDB-like input file.

## Contents

- `pdb_tools.py`: reusable atom-record and counting functions.
- `main.py`: command-line driver that imports `pdb_tools`.
- `data/structure.pdb`: sample structure.
- `expected_output.txt`: reference output.
- `ai_disclosure_document.md`: AI-use disclosure record.

## Requirements

Python 3.10 or later. Uses Python standard-library modules (`os`, `sys`, and `argparse`).

## Run

From this directory:

```bash
`python3 main.py data/structure.pdb`
```

## Expected output

```text
atoms: 7
chains: 2
residues: 3
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

The shared `atom_records(path)` generator yields parsed ATOM rows. The counting functions count all atom records, distinct chain IDs at field index 4, and distinct (chain ID, residue number) pairs at indices 4 and 5. Keep `main.py` and `pdb_tools.py` in the same folder so the import resolves.

## Optional extensions and additional tests

- Add a function returning distinct three-letter residue names.
- Parse standard PDB fixed-width columns rather than whitespace-separated fields.
- Add a module self-test.

## Data, reproducibility, and limitations

The data included in this folder: **structure.pdb**.

The sample file is whitespace-separated for simplicity. Standard PDB files use fixed-width columns, so this parser should not be treated as a general-purpose PDB parser. The disclosure file records AI assistance.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
