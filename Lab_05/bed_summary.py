#!/usr/bin/env python3
# LAB 05: this script WORKS but is messy. REFACTOR it into clean, type-hinted Python
# without changing what it prints:
#   - add type hints to the functions,
#   - use meaningful variable names,
#   - split the work into small, single-purpose functions,
#   - add a module docstring and a comment on the non-obvious line.

import sys

def calculate_interval_length(start: int, end: int) -> int:
    """Calculate the length of a BED interval."""
    # A BED interval is 0-based half-open, so its length is (end - start).
    return end - start

def summarize_path(path: str) -> tuple[int, int]:
    """Return the number of intervals and total covered base pairs."""
    interval_count = 0
    total_coverage_bp = 0

    with open(path) as bed_file:
        for line in bed_file:
            if line.strip() == '':
                continue

            fields = line.split()
            start_position = int(fields[1])
            end_position = int(fields[2])

            interval_length = calculate_interval_length(start_position, end_position)

            interval_count += 1
            total_coverage_bp += interval_length

    return (interval_count, total_coverage_bp)

def main() -> None:
    """Read the file path from command line arguments and print summary stats."""
    bed_file_path = sys.argv[1]
    interval_count, total_coverage_bp = summarize_path(bed_file_path)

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
