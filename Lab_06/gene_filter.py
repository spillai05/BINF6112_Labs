#!/usr/bin/env python3
"""Filter a gene table with comprehensions.
Run: python3 gene_filter.py data/genes.csv
-------------AI Use Disclosure-----------------------
Used Google Gemini for collaboration and held
    a conversation. Prompts available upon request.

AI ASSISTANT PROMPTS USED FOR DEVELOPMENT & DEBUGGING:

1. "How can I add additional checks to make sure my code works on invalid file 
   paths and csv files that are empty or in incorrect format? do not directly 
   give me the answer, I only struggle with syntax and where to place these 
   checks. I want to write these messages to stderr, not do a try catch."

2. "would this work for just checking for a valid file path?"

3. "can we simplify this a bit? how can I just check that the file is not empty 
   and it is in correct format?"

4. "I am getting the following error: UnboundLocalError: cannot access local 
   variable 'fh'. where it is not associated with a value?"

5. "why am I getting an error for accessing 'gc' now?"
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
