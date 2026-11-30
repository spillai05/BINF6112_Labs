"""tree_tools -- count the tips (leaves) of a Newick tree.

This module provides functions to count the tips (leaf labels)
in a Newick tree string, read Newick trees from an input file,
and process trees provided through command-line arguments.
"""
import sys
import argparse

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
        return newick.count(",") + 1

def get_input_path():
    """
        Parses command-line arguments to retrieve an input path.
    """
    parser = argparse.ArgumentParser(
        description = "Count the number of tips (leaves) in a Newick tree provided through an input file.",
    )
    parser.add_argument("-t",
                        "--tree",
                        type=str,
                        help="Path to the input file in Newick format",
                        required=False)
    args = parser.parse_args()
    return args

def read_tree_file(path_to_tree: str = "data/tree.nwk") -> list[str]:
    try:
        handle = open(path_to_tree, "r")
    except:
        sys.stderr.write(f"Error!Could not open file '{path_to_tree}' and read from it.\n")
        sys.exit(1)
    else:
        trees = [f"{tree.strip()};" for tree in handle.read().strip().split(";") if len(tree.strip()) >= 3]
        handle.close()
        return trees

def main(newick: str = "((A,B),(C,D));") -> None:
    ntips = count_tips(newick)
    sys.stdout.write(f"The tree {newick} has {ntips} tip(s).\n")
    return 

if __name__ == "__main__":
    args = get_input_path()
    trees = read_tree_file(args.tree)
    for newick in trees:
        main(newick)
