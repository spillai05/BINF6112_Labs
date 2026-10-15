"""tree_tools -- count the tips (leaves) of a Newick tree.

LAB 09: the function below has a BUG. Write tests in test_tree.py, run them, find the
bug, and fix it here.
"""


def count_tips(newick: str = "((A,B),(C,D));") -> int:
    """The function returns the number of tips (leaf labels) in a Newick tree string.
       Input: the tree (a string)
       Output: the number of tips (an integer)
       Example: the tree '(A,B);' has 2 tips
    """
    return newick.count(",") + 1    # BUG: this is off by one -- your tests should catch it
