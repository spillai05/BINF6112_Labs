#!/usr/bin/env python3
"""Nucleotide composition across all sequences in a FASTA, using NumPy.
Complete each TODO. Run: python3 composition.py data/sequences.fasta
"""
import sys
import numpy as np


def read_bases(path):
    """Return a list of all sequence characters (headers removed, uppercased)."""
    bases = []
    with open(path) as fh:
        for line in fh:
            if not line.startswith(">"):
                bases.extend(line.strip().upper())
    return bases


def main(path):
    arr = np.array(read_bases(path))
    count = 0
    for base in "ACGT":
        # TODO: print "base: count" where count = number of elements of arr equal to base
        #       (use np.sum(arr == base) and convert to int)
        count = int(np.sum(arr == base))
        print(f"{base}: {count}")    
    # TODO: gc = fraction of arr that is G or C (np.isin(arr, ["G","C"]).mean())
    gc = float(np.isin(arr, ["G","C"]).mean())
    # TODO: print f"GC fraction: {gc:.2f}"
    print(f"GC fraction: {gc:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
