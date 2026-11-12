#!/usr/bin/env python3
"""Biopython: summarize a GenBank record and count taxa in a Nexus tree.
In Colab or a fresh machine you may need: pip install biopython
Run: python3 gb_summary.py data/sample.gb data/tree.nex
"""
import sys
from Bio import SeqIO, Phylo


def main(gb_path, tree_path):
    record = SeqIO.read(gb_path, "genbank")
    # organism = record.annotations.get("organism", "unknown")
    organism = record.annotations.get("organism", "unknown")
    # cds = list of features whose .type == "CDS"
    cds = [feature for feature in record.features if feature.type == "CDS"]
    print(f"organism: {organism}")
    print(f"CDS features: {len(cds)}")
    tree = Phylo.read(tree_path, "nexus")
    # taxa = number of tips in the tree (tree.count_terminals())
    taxa = tree.count_terminals()
    print(f"tree taxa: {taxa}")

    # Stretch goals (written to stderr)
    
    #Gene names in CDS
    genes = [feature.qualifiers.get("gene", ["unknown"])[0] for feature in cds]

    #tip names in the tree
    tip_names = [t.name for t in tree.get_terminals()]

    sys.stderr.write(f"genes: {genes}\n")

    #Genbank sequence length
    sys.stderr.write(f"sequence length: {len(record.seq)}\n")

    sys.stderr.write(f"tip names: {tip_names}\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
