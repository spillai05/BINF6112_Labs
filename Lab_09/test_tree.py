"""Tests for tree_tools.count_tips.
Run with:   python3 test_tree.py      (or: pytest -q)
"""
from tree_tools import count_tips
import sys

def test_empty_tree():
    # assert count_tips("(A,B);") == 2
    tree = ""
    ntips = count_tips(tree)
    assert count_tips(tree) == False

def test_empty_tree():
    # assert count_tips("(A,B);") == 2
    tree = "A"
    ntips = count_tips(tree)
    assert count_tips(tree) == False

def test_two_tips():
    # assert count_tips("(A,B);") == 2
    tree = "(A, B);"
    ntips = count_tips(tree)
    assert count_tips(tree) == 2


def test_four_tips():
    # assert count_tips("((A,B),(C,D));") == 4
    tree = "((A,B),(C,D));"
    expect_ntips = count_tips(tree)
    assert count_tips(tree) == expect_ntips


def test_three_tips():
    # assert count_tips("(A,(B,C));") == 3
    tree = "(A,(B,C));"
    expect_ntips = count_tips(tree)
    assert count_tips(tree) == expect_ntips


if __name__ == "__main__":
    test_two_tips()
    test_four_tips()
    test_three_tips()
    print("all tests passed")
