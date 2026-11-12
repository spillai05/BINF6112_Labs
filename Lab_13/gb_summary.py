#!/usr/bin/env python3
"""Biopython: summarize a GenBank record and count taxa in a Nexus tree.
Complete each TODO. In Colab or a fresh machine you may need: pip install biopython
Run: python3 gb_summary.py data/sample.gb data/tree.nex
"""
import sys
from Bio import SeqIO, Phylo


def main(gb_path, tree_path):
    record = SeqIO.read(gb_path, "genbank")
    # TODO: organism = record.annotations.get("organism", "unknown")
    organism = record.annotations.get("organism", "unknown")
    # TODO: cds = list of features whose .type == "CDS"
    cds = [feature for feature in record.features if feature.type == "CDS"]
    print(f"organism: {organism}")
    print(f"CDS features: {len(cds)}")
    tree = Phylo.read(tree_path, "nexus")
    # TODO: taxa = number of tips in the tree (tree.count_terminals())
    taxa = tree.count_terminals()
    print(f"tree taxa: {taxa}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
