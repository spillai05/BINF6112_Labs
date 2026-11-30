#!/usr/bin/env python3
"""FASTQ read QC. Complete each TODO. Run: python3 fastq_qc.py data/reads.fastq

A FASTQ record is four lines: @id, sequence, '+', quality. A Phred quality score
is ord(char) - 33.
"""
import sys
import os

def main(path):
    
    # Validating file path
    if not os.path.isfile(path):
        sys.exit(f"Error: File '{path}' does not exist.")
    
    n = 0
    total_len = 0
    total_qual = 0
    total_qbases = 0
    with open(path) as fh:
        while True:
            header = fh.readline()
            if not header:
                break
            seq = fh.readline().strip()
            plus = fh.readline()
            qual = fh.readline().strip()
            # increment n (one record was read)
            n += 1 # adding 1 to n every time a record is read

            # add len(seq) to total_len
            total_len += len(seq) #adding the length of each sequence to var called total_len

            # add the sum of Phred scores of qual to total_qual
            #       (a Phred score is ord(char) - 33)
            total_qual += sum(ord(char) - 33 for char in qual) # added phred score calculation for each character quality and summed them
                        
            #add len(qual) to total_qbases
            total_qbases += len(qual) # incremented total_qbases with the length of quality
    print(f"reads: {n}")
    
    if n == 0:
        sys.exit("Error: No FASTQ reads found.")
    
    # print "mean read length: X" with X = total_len / n, one decimal
    mean_len = total_len / n # computed mean read length
    print(f"mean read length: {mean_len:.1f}") # printed using f string

    # print "mean quality (Phred): X" with X = total_qual / total_qbases, two decimals
    mean_qual = total_qual / total_qbases # computed mean quality
    print(f"mean quality (Phred): {mean_qual:.2f}") # printed using f string

if __name__ == "__main__":
    main(sys.argv[1])
