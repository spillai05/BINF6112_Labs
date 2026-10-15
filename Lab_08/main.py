#!/usr/bin/env python3
# Run python3 main.py data/structure.pdb
#-------------------AI use disclosure--------------------------
#Used Gemini and had a conversation. Prompts included in AI
#    disclosure file.
#--------------------------------------------------------------
"""Summarize a PDB structure using the pdb_tools module."""
import sys
import pdb_tools
import argparse


def main(path):
    try:
        sys.stdout.write(f"atoms: {pdb_tools.count_atoms(path)}\n")
        sys.stdout.write(f"chains: {pdb_tools.count_chains(path)}\n")
        sys.stdout.write(f"residues: {pdb_tools.count_residues(path)}\n")
    except (FileNotFoundError, ValueError) as err:
        sys.stderr.write(f"{err}\n")
        sys.exit(1)


# Check that file is being run with path argument
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", help="Path to pdb file (string)")
    args = parser.parse_args()
    main(args.path)
