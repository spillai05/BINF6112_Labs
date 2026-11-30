#!/usr/bin/env python3
"""Filter BLAST tabular hits with pandas.
Run: python3 blast_filter.py data/blast.tsv

BLAST -outfmt 6 is tab-separated. Here the columns are:
  query, subject, evalue, pident
"""
#----------------------------AI Use Disclosure---------------------------------
# Used Gemini, had a conversation. Prompts listed in AI disclosure.
# ------------------------------------------------------------------------------

import argparse
from pathlib import Path
import sys
import pandas as pd


def main(path):
    file_path = Path(path)

    # Validate file existence
    if not file_path.exists():
        sys.exit(f"Error: File '{path}' does not exist.")

    cols = ["query", "subject", "evalue", "pident"]

    try:
        # hits = read the TSV with pd.read_csv (sep tab, names=cols)
        hits = pd.read_csv(file_path, sep="\t", names=cols, usecols=[0, 1, 2, 3])

        # Significant hits are rows where evalue < 1e-5
        sig = hits[hits["evalue"] < 1e-5]

        # Applying the percentage identity filter separately
        high_identity = sig[sig["pident"] >= 80]

        # best = sig sorted by evalue, then groupby("query").first()
        best = high_identity.sort_values("evalue").groupby("query").first()

        print(f"significant hits: {len(sig)}")
        for query, row in best.iterrows():
            print(f"{query} -> {row['subject']}")

        # Stretch goal 2: Write best hits to CSV
        best.to_csv("best_hits.csv")

        # Stretch goal 3: Report distinct queries to stderr (keeps stdout matching exact original output)
        sys.stderr.write(f"distinct queries with significant hits: {len(best)}\n")

    except Exception as e:
        sys.exit(f"Error: Could not process file '{path}'. {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
    description="Filter BLAST tabular hits by e-value and percentage identity."
    )
    parser.add_argument("input", help="Path to BLAST file", type=str)
    args = parser.parse_args()
    main(args.input)
