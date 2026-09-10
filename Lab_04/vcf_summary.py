#!/usr/bin/env python3
"""VCF variant summary. Complete each TODO. Run: python3 vcf_summary.py data/variants.vcf

You may use an AI assistant to help. If you do, you MUST fill in the disclosure below,
and you are responsible for the correctness of the code -- so complete the self-test too.
"""
import sys
from collections import Counter

# --- AI-use disclosure -------------------------------------------------------
# TODO: If you used an AI tool, state which one, what you used it for, and your prompt(s).
#       If you did not, write "No AI used."
# -----------------------------------------------------------------------------


def classify(ref, alt):
    """Return 'SNP' if this is a single-base substitution, else 'indel'."""
    #Checking if the VCF file's reference sequence and the alternative sequence match in length, 
    #    then you know it was a substution (SNP), otherwise it is an insertion/deletion (indel) 
    #    and return output accordingly.
    if len(ref) == 1 and len(alt) == 1:
        return 'SNP'
    else:
        return 'indel'


def test_classify():
    #Checking if a supposed substitution between the reference function and the alternative sequence returns 'SNP'
    assert classify('A', 'T') == 'SNP'
    #Checking that a hypothetical deletion between reference and alternative sequence returns 'indel'
    assert classify('AT', 'A') == 'indel'
    #Checking that a hypothetical insertion between reference and alternative sequence returns 'indel'
    assert classify('G', 'GTT') == 'indel'


def main(path):
    test_classify()                      # validate the helper before using it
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
            #adding 1 to snps if that is what the classify function returns, else adding 1 to indel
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
