#!/usr/bin/env python3

"""
Tests for tree_tools.count_tips.
Run with:
$ python3 test_tree.py
OR
$ pytest -q
"""

import sys
from tree_tools import count_tips

def test_empty_tree():
    tree = ""
    assert count_tips(tree) == False

def test_no_commas():
    tree = "A"
    assert count_tips(tree) == False

def test_two_tips():
    tree = "(A,B);"
    ntips = count_tips(tree)
    assert count_tips(tree) == 2

def test_four_tips():
    tree = "((A,B),(C,D));"
    expect_ntips = 4
    assert count_tips(tree) == expect_ntips

def test_miss_open_par():
    tree = "A,B),C,D));"
    assert count_tips(tree) == False

def test_miss_close_par():
    tree = "((A,B,(C,D;"
    assert count_tips(tree) == False

def test_unbalanced():
    assert count_tips("(A,B),(C,D));") == False
    assert count_tips("((A,B,(C,D));") == False
    assert count_tips("((A,B),(C,D);") == False
    assert count_tips("((A,B),C,D));") == False

def test_three_tips():
    tree = "(A,(B,C));"
    expect_ntips = 3
    assert count_tips(tree) == expect_ntips

if __name__ == "__main__":
    test_two_tips()
    test_four_tips()
    test_three_tips()
    print("all tests passed")
