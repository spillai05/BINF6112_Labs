#!/usr/bin/env python3
"""Filter a gene table with comprehensions.
Run: python3 gene_filter.py data/genes.csv
-------------AI Use Disclosure-----------------------
Used Google Gemini for collaboration and held
    a conversation. Prompts available upon request.
-----------------------------------------------------
"""
import csv
import os
import sys


def main(path):

    #Checking for a valid file path
    if not os.path.exists(path):
        sys.stderr.write(f"error: {path} not found\n")
        sys.exit(1)

    with open(path) as fh:
            reader = csv.DictReader(fh)
    
            #Check if the file is completely empty (no headers)
            if reader.fieldnames is None:
                sys.stderr.write("error: file is empty\n")
                sys.exit(1)

            #Check if the CSV has the required headers/format
            required = {'gene', 'length', 'gc'}
            if not required.issubset(reader.fieldnames):
                sys.stderr.write("error: incorrect CSV format\n")
                sys.exit(1)

            rows = list(reader)

    #Check if file had headers but no data rows
    if not rows:
        sys.stderr.write("error: file contains no data\n")
        sys.exit(1)
    
    #A comprehension that checks whether each r (a single row) in all the csv rows has a decimal 'gc' value > 0.5.
    gc_rich = [r for r in rows if float(r['gc']) > 0.5]
    
    #A comprehension that makes a sorted list of the "gene" values/names in gc_rich.
    names = sorted(r['gene'] for r in gc_rich)
    
    #A comprehension that computes mean length of gc_rich genes by
    #   adding the length of each gene per row in gc_rich and 
    #   dividing it by the total gene count of the gc_rich list.
    mean_len = sum(int(r['length']) for r in gc_rich) / len(gc_rich) if gc_rich else 0
    
    print(f"GC-rich genes: {', '.join(names)}")
    print(f"mean length of GC-rich genes: {mean_len:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
