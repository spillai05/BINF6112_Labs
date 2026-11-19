#!/usr/bin/env python3
"""Make a volcano plot from an expression table and save it as volcano.png.
Run: python3 volcano.py data/expression.csv
"""
import sys, os
import argparse
import pandas as pd
import matplotlib
matplotlib.use("Agg")               # save to a file without a display
import matplotlib.pyplot as plt


def main(path):
    
    # Check for valid file path
    if not os.path.isfile(path):
        sys.stderr.write(f"Error: Gene expression CSV file not found: {path}\n")
        sys.exit(1)
    
    df = pd.read_csv(path)
    sig = df["padj"] < 0.05
    fig, ax = plt.subplots()
    # Scatter the non-significant points df.loc[~sig, "log2fc"] vs df.loc[~sig, "neglog10p"]
    #       in color "grey" with label "ns"
    ax.scatter(df.loc[~sig, "log2fc"], df.loc[~sig, "neglog10p"], color="grey", label="ns")
    # Scatter the significant points df.loc[sig, "log2fc"] vs df.loc[sig, "neglog10p"]
    #       in color "crimson" with label "significant"
    ax.scatter(df.loc[sig, 'log2fc'], df.loc[sig, 'neglog10p'],
                    color='crimson', label='significant')

    # Stretch goal 1: Title & horizontal significance threshold (-log10(0.05) ≈ 1.301)
    ax.set_title("Volcano Plot")
    ax.axhline(1.301, color="black", linestyle="--")
    
    # Set the x-axis label to "log2 fold change"  (ax.set_xlabel(...))
    ax.set_xlabel('log2 fold change')
    ax.set_ylabel("-log10(p)")
    ax.legend()
    
    # Stretch goal 3: Save at 300 dpi
    fig.savefig("volcano.png", dpi=300)
    
    print(f"significant genes: {int(sig.sum())}")
    print("saved volcano.png")

# Check for if no path was provided
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
            description="Create a volcano plot from an expression table."
        )
    parser.add_argument("path", help="Path to the expression CSV file.")
    args = parser.parse_args()
    main(args.path)
