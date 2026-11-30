# Lab 09: Testing a Newick phylogenetic tree tip counter

**Course context:** BINF 6112 / BINF 8112, Programming II  
**Topic:** Unit testing, debugging, and Newick trees

## Overview

Newick is a compact text representation of phylogenetic trees. This exercise tests a function that counts terminal taxa (tips) in a Newick string. The repository includes a module, a test script, and valid and invalid example tree files.

## Contents

- `tree_tools.py`: Newick tip-counting function and input helpers.
- `test_tree.py`: tests for the tip counter.
- `data/tree.nwk`, `data/four_taxon_tree.nwk`: example trees.
- `data/empty.nwk`, `data/invalid.nwk`: edge-case inputs.
- `expected_output.txt`: expected test-run message.

## Requirements

Python 3.10 or later. The included test script uses the standard library. Pytest is optional.

## Run

From this directory:

```bash
`python3 test_tree.py`
```

## Expected output

```text
all tests passed
```

Compare the program's standard output with `expected_output.txt` where applicable.

## Method

The tests cover empty input, a single label, two-tip and multi-tip examples, and malformed or unbalanced parentheses. For example, `((A,B),(C,D));` has four tips, while `(A,(B,C));` has three. If pytest is installed, you can also run `python3 -m pytest -q`.

## Optional extensions and additional tests

- Add a test for a single-tip tree such as `A;`.
- Add a function returning sorted tip labels.
- Test malformed input and explicit error behavior.

## Data, reproducibility, and limitations

The data included in this folder: **tree.nwk, four_taxon_tree.nwk, empty.nwk, invalid.nwk**.

The current implementation uses basic string checks and comma counting. It is an instructional example rather than a complete Newick parser; quoted labels, comments, and branch-length syntax require more comprehensive parsing. The direct test script runs its selected test functions.

## Citation and reuse

For the original code in this lab, cite **Shanthi Pillai, BINF 6112 Bioinformatics Programming Labs** and link to https://github.com/spillai05/BINF6112_Labs. The repository-level `CITATION.cff` contains citation metadata; see the repository-level `LICENSE` for software licensing.

Sample data, course materials, and other third-party content may have separate owners or reuse terms. The repository license does not override those terms.

## Reproducibility

Run the command from the lab directory so relative paths resolve. Compare the result with the included `expected_output.txt` when provided.
