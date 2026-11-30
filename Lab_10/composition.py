#!/usr/bin/env python3
"""Nucleotide composition across all sequences in a FASTA, using NumPy.

Run: python3 composition.py -i data/sequences.fasta
"""

# ----------------AI Use Disclosure---------------------------------
# Used Gemini, had a conversation. Prompts listed in AI disclosure.
# ------------------------------------------------------------------
import argparse
import os
import sys
from typing import Dict, List

import numpy as np

IUPAC = set("ACGTRYSWKMBDHVN")

def rna_to_dna(sequence: str) -> str:
    """Convert RNA uracil (U) to DNA thymine (T)."""
    return sequence.replace("U", "T")


def read_bases(path: str) -> List[str]:
    """Read sequence bases from a FASTA file, skipping headers.

    Args:
        path: Path to the FASTA input file.

    Returns:
        List of upper-case sequence characters.
    """
    if not os.path.exists(path):
        sys.stderr.write(f"Error: File '{path}' does not exist.\n")
        sys.exit(1)

    seen_ids = set()
    bases: List[str] = []
    has_header = False
    seq_len = 0

    try:
        with open(path) as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(">"):
                    if has_header and seq_len == 0:
                        sys.stderr.write("Error: Empty sequence found in FASTA.\n")
                        sys.exit(1)
                    has_header = True
                    
                    header_parts = line[1:].split()
                    if not header_parts:
                        sys.stderr.write("Error: FASTA header missing sequence ID.\n")
                        sys.exit(1)
                    seq_id = header_parts[0]

                    if seq_id in seen_ids:
                        sys.stderr.write(f"Error: Duplicate sequence ID '{seq_id}'.\n")
                        sys.exit(1)
                    seen_ids.add(seq_id)
                    seq_len = 0
                else:
                    if not has_header:
                        sys.stderr.write("Error: Invalid FASTA format (must start with header).\n")
                        sys.exit(1)
                    seq_bases = rna_to_dna(line.upper())
                    if not set(seq_bases).issubset(IUPAC):
                        sys.stderr.write("Error: Non-IUPAC nucleotide character found.\n")
                        sys.exit(1)
                    bases.extend(seq_bases)
                    seq_len += len(seq_bases)

        if not has_header or seq_len == 0:
            sys.stderr.write("Error: FASTA file is invalid or last sequence is empty.\n")
            sys.exit(1)

    except OSError as e:
        sys.stderr.write(f"Error opening or reading file {path}: {e}\n")
        sys.exit(1)

    return bases


def filter_valid_bases(arr: np.ndarray) -> np.ndarray:
    """Filter non-ACGT characters and report excluded bases.

    Args:
        arr: Array containing raw sequence characters.

    Returns:
        Array containing only valid ACGT characters.
    """
    valid_mask = np.isin(arr, ["A", "C", "G", "T"])
    valid_arr = arr[valid_mask]

    ambiguous_count = arr.size - valid_arr.size
    if ambiguous_count > 0:
        sys.stderr.write(
            f"Warning: {ambiguous_count} ambiguous nucleotide(s) excluded.\n"
        )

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

    arr = np.array(bases_list)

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