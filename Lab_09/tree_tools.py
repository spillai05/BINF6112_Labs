"""tree_tools -- count the tips (leaves) of a Newick tree.

LAB 09: the function below has a BUG. Write tests in test_tree.py, run them, find the
bug, and fix it here.
"""
import sys

def count_tips(newick: str = "((A,B),(C,D));") -> int:
    """The function returns the number of tips (leaf labels) in a Newick tree string.
       Input: the tree (a string)
       Output: the number of tips (an integer)
       Example: the tree '(A,B);' has 2 tips
    """
    newick = newick.strip()
    if not newick:
        sys.stderr.write(f"Error! Empty Newick string.\n")
        return False
    elif newick.count(",") == 0:
        sys.stderr.write(f"Error! The tree {newick} has no commas.\n")
        return False
    elif newick.count("(") == 0:
        sys.stderr.write(f"Error! The tree {newick} has no open parenthesis.\n")
        return False
    elif newick.count(")") == 0:
        sys.stderr.write(f"Error! The tree {newick} has no close parenthesis.\n")
        return False
    elif newick.count("(") != newick.count(")"):
        sys.stderr.write(f"Error! The tree {newick} is unbalanced.\n")
        return False
    else:
        return newick.count(",") + 1    # This is off by one -- your tests should catch it
