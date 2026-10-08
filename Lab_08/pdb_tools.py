"""pdb_tools -- a small toolkit for summarizing PDB structures.
LAB 08: complete each TODO. (Our sample PDB is whitespace-separated for simplicity;
real PDB files use fixed columns.)

Field layout after line.split():
  [0]=ATOM  [1]=serial  [2]=atom  [3]=residue  [4]=chain  [5]=resSeq  ...
"""
import sys
import os

def atom_records(path):
    """Yield the whitespace-split fields of each ATOM line in a PDB file."""
    # Checking for a valid file path
    if not os.path.exists(path):
        sys.stderr.write(f"error: {path} not found\n")
        sys.exit(1)
    
    # Checking for an empty file
    if os.path.getsize(path) == 0:
        sys.stderr.write(f"error: {path} is empty\n")
        sys.exit(1)
    
    with open(path) as fh:
        for line in fh:
            clean_line = line.strip() #stripping any whitespace in the front and end of the line
            if clean_line.upper().startswith("ATOM"): #covering case-sensitivity in file
                fields = clean_line.split()
                if len(fields) >= 6: #checking that there is the correct number of fields
                    yield fields


def count_atoms(path):
    """Return the number of ATOM records"""
    count = 0
    for record in atom_records(path):
        count += 1
    return count


def count_chains(path):
    """Return the number of DISTINCT chain IDs (field index 4)"""
    return len({f[4] for f in atom_records(path) if len(f) > 4}) #preventing IndexError if line doesn't have chain ID


def count_residues(path):
    """Return the number of DISTINCT (chain, resSeq) pairs (indices 4 and 5)"""
    return len({(f[4], f[5]) for f in atom_records(path) if len(f) > 5})
