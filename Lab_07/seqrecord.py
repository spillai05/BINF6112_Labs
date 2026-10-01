#!/usr/bin/env python3
"""Parse a FASTA into SequenceRecord objects and report per-record stats.
Complete each TODO. Run: python3 seqrecord.py data/sequences.fasta
"""
import sys
import os


class SequenceRecord:
    def __init__(self, identifier, seq):
        self.identifier = identifier
        self.seq = seq.upper()

    def __len__(self):
        return len(self.seq)

    def gc_content(self):
        return sum(b in 'GC' for b in self.seq) / len(self.seq)


def read_fasta(path):
    """Yield SequenceRecord objects from a FASTA file."""

    #Checking for a valid file path
    if not os.path.exists(path):
        sys.stderr.write(f"error: {path} not found\n")
        sys.exit(1)

    identifier, seq = None, []
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith(">"):
                if identifier is not None:
                    yield SequenceRecord(identifier, "".join(seq))
                identifier, seq = line[1:], []
            else:
                seq.append(line)
    if identifier is not None:
        yield SequenceRecord(identifier, "".join(seq))


def main(path):
    for record in read_fasta(path):
        print(f"{record.identifier}\t{len(record)}\t{record.gc_content():.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
