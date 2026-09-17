#!/usr/bin/env python3
# Paste 'python3 bed_summary.py data/regions.bed' into terminal to run
#--------------------AI use Disclosure--------------------------
#Used Gemini, had a conversation on explaining the lab and helping
#    with syntax. Prompts available upon request.
#---------------------------------------------------------------

import sys

def calculate_interval_length(start: int, end: int) -> int:
    """Calculate the length of a BED interval."""
    # A BED interval is 0-based half-open, so its length is (end - start).
    return end - start

def summarize(path: str) -> tuple[int, int]:
    """Return the number of intervals and total covered base pairs."""
    interval_count = 0
    total_coverage_bp = 0

    with open(path) as bed_file:
        for line in bed_file:
            if line.strip() == '':
                continue

            fields = line.split()
            #verifying that the BED line format contains 3 values
            if len(fields) < 3:
                raise ValueError(f"Invalid BED line format: {line}")

            start_position = int(fields[1])
            end_position = int(fields[2])

            interval_length = calculate_interval_length(start_position, end_position)

            interval_count += 1
            total_coverage_bp += interval_length

    return (interval_count, total_coverage_bp)

def main() -> None:
    """Validate input argument, calculate summary stats, and display output."""
    # Check if a file path argument was provided
    if len(sys.argv) < 2:
        sys.stderr.write("Error: Missing file argument.\n")
        sys.stderr.write("Usage: python3 bed_summary.py <path_to_bed_file>\n")
        sys.exit(1)

    bed_file_path = sys.argv[1]

    # Safely handle missing file errors
    try:
        interval_count, total_coverage_bp = summarize(bed_file_path)
    except FileNotFoundError:
        sys.stderr.write(f"Error: File '{bed_file_path}' not found.\n")
        sys.exit(1)

    print(f'intervals: {interval_count}')
    print(f'total covered bp: {total_coverage_bp}')

if __name__ == "__main__":
    main()

"""
def go(f):
    x=open(f); n=0; t=0
    for l in x:
        if l.strip()=='':continue
        p=l.split()
        n=n+1
        t=t+(int(p[2])-int(p[1]))
    print('intervals: '+str(n))
    print('total covered bp: '+str(t))
go(sys.argv[1])
"""
