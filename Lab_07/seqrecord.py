#!/usr/bin/env python3
"""
Parse a FASTA into SequenceRecord objects and report per-record stats.
Run: python3 seqrecord.py data/sequences.fasta
--------------------AI use disclosure---------------------------------
Used ChatGPT for help with adding certain checks- had a conversation. 
Prompts available in AI disclosure.
----------------------------------------------------------------------
"""
import sys
import os
import argparse


class SequenceRecord:
    """Initializing SequenceRecord instance of a sequence."""
    def __init__(self, identifier, seq):
        self.identifier = identifier
        self.seq = seq.upper()

    """Returning the integer length of a sequence."""
    def __len__(self):
        return len(self.seq)

    """Returning the gc_content as a decimal."""
    def gc_content(self):
        # Check if length is 0 to prevent ZeroDivisionError
        if len(self.seq) == 0:
            return 0
        return sum(b in 'GC' for b in self.seq) / len(self.seq)


def read_fasta(path):
    """Yield SequenceRecord objects from a FASTA file."""

    # Checking for a valid file path
    if not os.path.exists(path):
        sys.stderr.write(f"error: {path} not found\n")
        sys.exit(1)

    # Checking for an empty file
    if os.path.getsize(path) == 0:
        sys.stderr.write(f"error: {path} is empty\n")
        sys.exit(1)

    identifier, seq = None, []
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")

            # Check for blank lines
            if not line:
                continue

            if line.startswith(">"):
                if identifier is not None:
                    # Check for an entry with no sequence
                    if not seq:
                        sys.stderr.write("error: FASTA entry has no sequence\n")
                        sys.exit(1)
                    yield SequenceRecord(identifier, "".join(seq))
                
                identifier, seq = line[1:], []
                
                # Check for an empty identifier
                if not identifier:
                    sys.stderr.write("error: FASTA header has no identifier\n")
                    sys.exit(1)

            else:
                # Check for invalid FASTA format
                if identifier is None:
                    sys.stderr.write("error: invalid FASTA format\n")
                    sys.exit(1)

                 # Check for invalid DNA characters
                if any(base.upper() not in "ACGTN" for base in line):
                    sys.stderr.write("error: invalid DNA sequence\n")
                    sys.exit(1)

                seq.append(line)
    
    if identifier is not None:
        # Check if the last entry is missing a sequence
        if not seq:
            sys.stderr.write(
                "error: FASTA entry has no sequence\n"
            )
            sys.exit(1)
        yield SequenceRecord(identifier, "".join(seq))


def main(path):
    for record in read_fasta(path):
        print(f"{record.identifier}\t{len(record)}\t{record.gc_content():.2f}")

# Check that file is being run with path argument
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", help="path to FASTA file")
    args = parser.parse_args()
    main(args.path)
