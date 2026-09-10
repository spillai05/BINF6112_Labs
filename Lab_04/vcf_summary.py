#!/usr/bin/env python3
"""
VCF variant summary. Run: python3 vcf_summary.py data/variants.vcf
--- AI-use disclosure -------------------------------------------------------
No AI used.
-----------------------------------------------------------------------------
A VCF (Variant Call Format) file shows a shortened "summary" of the changes between two DNA sequences.
The file has metadata such as the chromosome number (e.g: chr1), position (POS), ID, reference sequence (REF), 
    alternative sequence (ALT), QUAL, FILTER, and INFO.
VCF files make it easy for scientists to see single nucleotide polymorphisms (SNPs), insertions/deletions (indels), 
    and other structural variations when comparing DNA sequences.
"""
import sys
from collections import Counter


def classify(ref, alt):
    """Return 'SNP' if this is a single-base substitution, else 'indel'."""
    #Checking if the VCF file's reference (ref) sequence and the alternative (alt) sequence match in length, 
    #    then you know it was a substution (SNP), otherwise it is an insertion/deletion (indel) 
    #    and return output accordingly.
    if len(ref) == 1 and len(alt) == 1:
        return 'SNP'
    else:
        return 'indel'


#Testing all edge cases of the classify(ref, alt) function by calling it with different sequences
def test_classify():
    #Checking if a hypothetical substitution between the reference ('A') function and the alternative ('T') sequence returns 'SNP'
    assert classify('A', 'T') == 'SNP'
    #Checking that a hypothetical deletion between the reference ('AT') and alternative ('T') sequence returns 'indel'
    assert classify('AT', 'A') == 'indel'
    #Checking that a hypothetical insertion between the reference ('G') and alternative ('GTT') sequence returns 'indel'
    assert classify('G', 'GTT') == 'indel'


def main(path):
    test_classify() # validate the helper before using it
    snps = indels = 0
    per_chrom = Counter()
    with open(path) as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            fields = line.rstrip("\n").split("\t")
            chrom, ref, alt = fields[0], fields[3], fields[4]
            per_chrom[chrom] += 1

            #Calling the classify function with the reference and alternative sequences
            #Adding 1 to snps if that is what the classify function returns, else adding 1 to indel
            if classify(ref, alt) == 'SNP':
                snps += 1
            else:
                indels += 1

    print(f"SNPs: {snps}")
    print(f"indels: {indels}")
    print("variants per chromosome:")
    for chrom in sorted(per_chrom):
        print(f"  {chrom}\t{per_chrom[chrom]}")


if __name__ == "__main__":
    main(sys.argv[1])
