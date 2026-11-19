#!/usr/bin/env python3
"""Make a volcano plot from an expression table and save it as volcano.png.
Run: python3 volcano.py data/expression.csv
"""
import sys
import argparse
import pandas as pd
import matplotlib
matplotlib.use("Agg")               # save to a file without a display
import matplotlib.pyplot as plt


def main(path):
    df = pd.read_csv(path)
    sig = df["padj"] < 0.05
    fig, ax = plt.subplots()
    ax.scatter(df.loc[~sig, "log2fc"], df.loc[~sig, "neglog10p"], color="grey", label="ns")
    # TODO: scatter the significant points df.loc[sig, "log2fc"] vs df.loc[sig, "neglog10p"]
    #       in color "crimson" with label "significant"
    ax.scatter(df.loc[sig, 'log2fc'], df.loc[sig, 'neglog10p'],
                    color='crimson', label='significant')
    # TODO: set the x-axis label to "log2 fold change"  (ax.set_xlabel(...))
    ax.set_xlabel('log2 fold change')
    ax.set_ylabel("-log10(p)")
    ax.legend()
    fig.savefig("volcano.png", dpi=150)
    print(f"significant genes: {int(sig.sum())}")
    print("saved volcano.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
            description="Create a volcano plot from an expression table."
        )
    parser.add_argument("path", help="Path to the expression CSV file.")
    args = parser.parse_args()
    main(args.path)
