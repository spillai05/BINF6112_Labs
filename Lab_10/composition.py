#!/usr/bin/env python3
"""Nucleotide composition across all sequences in a FASTA, using NumPy.
Run: python3 composition.py -i data/sequences.fasta
"""
#----------------AI Use Disclosure---------------------------------
# Used Gemini, had a conversation. Prompts listed in AI disclosure.
#------------------------------------------------------------------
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
        sys.stderr.write(f"Error opening or reading file {path}: {e}\n")
        sys.exit(1)
    return bases


def main(path):
    bases_list = read_bases(path)
    sys.stderr.write(f"List of bases:\n{bases_list}\n")
    arr = np.array(bases_list)
    sys.stderr.write(f"Numpy array of bases:\n{arr}\n")

    # Filter out non-ACGT characters so invalid characters don't dilute the GC fraction
    valid_mask = np.isin(arr, ["A", "C", "G", "T"]) # Very strict DNA filtering: only A, C, G, T are considered valid
    valid_arr = arr[valid_mask]
    
    # Edge case: Empty file or header-only file
    if valid_arr.size == 0:
        sys.stderr.write("Error: No valid ACGT entries found in FASTA file.\n")
        sys.exit(1)

    for base in "ACGT":
        # print "base: count" where count = number of elements of array (arr) equal to base
        count = int(np.sum(valid_arr == base))
        sys.stdout.write(f"{base}: {count}\n")
    # gc = fraction of arr that is G or C
    gc = float(np.isin(valid_arr, ["G","C"]).mean())
    # print the GC fraction as a float with 2 decimal places
    sys.stdout.write(f"GC fraction: {gc:.2f}\n")

# Check that file is being run with path argument
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", help="Path to FASTA file", type=str, required=True)
    args = parser.parse_args()
    main(args.input)
