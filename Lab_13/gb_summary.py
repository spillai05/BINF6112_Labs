#!/usr/bin/env python3
"""Biopython: summarize a GenBank record and count taxa in a Nexus tree.
In Colab or a fresh machine you may need: pip install biopython
Run: python3 gb_summary.py data/sample.gb data/tree.nex
"""
#---------------------------AI Use Disclosure---------------------------------
# Used Gemini to assist with debugging and stretch goals. Had a conversation.
# Prompts listed in disclosure file.
#-----------------------------------------------------------------------------
import argparse
import os
import sys
from Bio import SeqIO, Phylo


def main(gb_path, tree_path):

    # Check for valid file paths
    if not os.path.isfile(gb_path):
        sys.stderr.write(f"Error: GenBank file not found: {gb_path}\n")
        sys.exit(1)
    if not os.path.isfile(tree_path):
        sys.stderr.write(f"Error: Nexus tree file not found: {tree_path}\n")
        sys.exit(1)
    
    record = SeqIO.read(gb_path, "genbank")
    
    # organism = record.annotations.get("organism", "unknown")
    organism = record.annotations.get("organism", "unknown")
    
    # Extract all coding sequence (CDS) features from the GenBank record.
    cds = [feature for feature in record.features if feature.type == "CDS"]
    print(f"organism: {organism}")
    print(f"CDS features: {len(cds)}")
    
    tree = Phylo.read(tree_path, "nexus")
    
    # Count the terminal tips (taxa) in the Nexus tree.
    taxa = tree.count_terminals()
    print(f"tree taxa: {taxa}")

    # Stretch goals (written to stderr)
    
    # Gene names in CDS
    genes = [feature.qualifiers.get("gene", ["unknown"])[0] for feature in cds]

    # Tip names in the tree
    tip_names = [t.name for t in tree.get_terminals()]

    sys.stderr.write(f"genes: {genes}\n")

    #Genbank sequence length
    sys.stderr.write(f"sequence length: {len(record.seq)}\n")

    sys.stderr.write(f"tip names: {tip_names}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Summarize a GenBank record and count taxa in a Nexus tree."
    )
    parser.add_argument("gb_path", help="Path to GenBank file")
    parser.add_argument("tree_path", help="Path to Nexus tree file")
    args = parser.parse_args()

    main(args.gb_path, args.tree_path)
