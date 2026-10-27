#!/usr/bin/env python3
"""Nucleotide composition across all sequences in a FASTA, using NumPy.

Run: python3 composition.py -i data/sequences.fasta
"""

# ----------------AI Use Disclosure---------------------------------
# Used Gemini, had a conversation. Prompts listed in AI disclosure.
# ------------------------------------------------------------------
import argparse
import sys
from typing import Dict, List

import numpy as np


def read_bases(path: str) -> List[str]:
    """Read sequence bases from a FASTA file, skipping headers.

    Args:
        path: Path to the FASTA input file.

    Returns:
        List of upper-case sequence characters.
    
    Raises:
        SystemExit: If the file cannot be opened or read.
    """
    bases: List[str] = []
    try:
        with open(path) as fh:
            for line in fh:
                if not line.startswith(">"):
                    bases.extend(line.strip().upper())
    except OSError as e:
        sys.stderr.write(f"Error opening or reading file {path}: {e}\n")
        sys.exit(1)
    return bases


def filter_valid_bases(arr: np.ndarray) -> np.ndarray:
    """Filter non-ACGT characters and validate that valid bases exist.

    Args:
        arr: Array containing raw sequence characters.

    Returns:
        Array containing only valid ACGT characters.
    """
    valid_mask = np.isin(arr, ["A", "C", "G", "T"])
    valid_arr = arr[valid_mask]

    if valid_arr.size == 0:
        sys.stderr.write("Error: No valid ACGT entries found in FASTA file.\n")
        sys.exit(1)

    return valid_arr


def compute_base_counts(valid_arr: np.ndarray) -> Dict[str, int]:
    """Calculate counts for each standard nucleotide base (A, C, G, T).

    Args:
        valid_arr: Array containing valid ACGT characters.

    Returns:
        Dictionary mapping base characters to their total counts.
    """
    counts: Dict[str, int] = {}
    for base in "ACGT":
        counts[base] = int(np.sum(valid_arr == base))
    return counts


def compute_gc_fraction(valid_arr: np.ndarray) -> float:
    """Calculate the GC fraction from valid sequence bases.

    Args:
        valid_arr: Array containing valid ACGT characters.

    Returns:
        Fraction of valid bases that are 'G' or 'C'.
    """
    return float(np.isin(valid_arr, ["G", "C"]).mean())


def print_results(base_counts: Dict[str, int], gc_fraction: float) -> None:
    """Print nucleotide counts and formatted GC fraction to standard output.

    Args:
        base_counts: Dictionary mapping base characters to counts.
        gc_fraction: Calculated GC fraction value.
    """
    for base, count in base_counts.items():
        sys.stdout.write(f"{base}: {count}\n")
    sys.stdout.write(f"GC fraction: {gc_fraction:.2f}\n")


def main(path: str) -> None:
    """Orchestrate reading, filtering, computation, and output.

    Args:
        path: Path to the FASTA input file.
    """
    bases_list = read_bases(path)
    sys.stderr.write(f"List of bases:\n{bases_list}\n")

    arr = np.array(bases_list)
    sys.stderr.write(f"Numpy array of bases:\n{arr}\n")

    valid_arr = filter_valid_bases(arr)
    base_counts = compute_base_counts(valid_arr)
    gc = compute_gc_fraction(valid_arr)

    print_results(base_counts, gc)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-i", "--input", help="Path to FASTA file", type=str, required=True
    )
    args = parser.parse_args()
    main(args.input)