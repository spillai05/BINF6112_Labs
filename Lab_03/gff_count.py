#!/usr/bin/env python3
"""Count features per type in a GFF3 file. Complete each TODO, following the pseudocode.
Run: python3 gff_count.py data/annotations.gff3

Pseudocode:
  create an empty counter
  for each line in the file:
      if the line starts with '#' or is blank: skip it
      split the line on tabs; the feature type is column 3 (index 2)
      add 1 to the counter for that feature type
  for each feature type in sorted order:
      print the type and its count, separated by a tab
"""
import sys
from collections import Counter


def main(path):
    counts = Counter()
    with open(path) as fh:
        for line in fh:
            #Passing the line if it starts with a '#' or if the line, stripped of other characters, is blank
            if line.startswith('#') or line.strip() == '':
                continue
                
            #stripping the current line being read in the file and splitting it into substrings by the tab spaces
            #saving the second index (substring) of each line, which is the feature type, into a variable called feature_type
            split_line = line.rstrip().split('\t') 
            feature_type = split_line[2]

            # TODO: add 1 to counts for that feature type
            counts[feature_type] += 1   #adding 1 to every specific feature count each time it is found in a line
    # TODO: for each feature type in sorted(counts), print "type<TAB>count"
    for feature_type in sorted(counts): #traversing through the sorted feature type groups
        print(feature_type, counts[feature_type], sep='\t') #printing each feature type and respective count, separated by a single tab

if __name__ == "__main__":
    main(sys.argv[1])
