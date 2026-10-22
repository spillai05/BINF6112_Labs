#!/usr/bin/env python3
"""Nucleotide composition across all sequences in a FASTA, using NumPy.
Run: python3 composition.py data/sequences.fasta
"""
import sys
import numpy as np
import argparse


def read_bases(path):
    """Return a list of all sequence characters (headers removed, uppercased)."""
    bases = []
    try:
        with open(path) as fh:
            for line in fh:
                if not line.startswith(">"):
                    bases.extend(line.strip().upper())
    except OSError as e:
        sys.stdout.write(f"Error opening file: {e}\n")
        sys.exit(1)
    return bases


def main(path):
    arr = np.array(read_bases(path))

    # Edge case: Empty file, header-only file, or no valid bases
    if arr.size == 0:
        sys.stdout.write("Error: No valid ACGT bases found in FASTA file.\n")
        sys.exit(1)

    for base in "ACGT":
        # print "base: count" where count = number of elements of array (arr) equal to base
        count = int(np.sum(arr == base))
        print(f"{base}: {count}")    
    # gc = fraction of arr that is G or C
    gc = float(np.isin(arr, ["G","C"]).mean())
    # print the GC fraction as a float with 2 decimal places
    print(f"GC fraction: {gc:.2f}")

# Check that file is being run with path argument
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", help="Path to FASTA file (string)")
    args = parser.parse_args()
    main(args.path)
