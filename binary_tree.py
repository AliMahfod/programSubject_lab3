"""
Binary Tree Generator

This code provides a recursive function to build a binary tree based on student-specific generation formulas.
"""

from typing import Dict, Any, Callable, Tuple
from collections import namedtuple


def gen_bin_tree(height: int = 5, root: int = 1, student_number: int = 1) -> Dict[str, Any]:
    """
    Recursively generate a binary tree based on the given height, root, and student number.

    args:
        height (int): number of levels including the root. Must be >= 1.
        root (int): The root value of the current node.
        student_number (int): Student number used to select specific left/right generation formulas.

    ret:
        Dict[str, Any]: Dictionary representing the binary tree with keys: 'root', 'left', and 'right'.
    """
    if height <= 0:
        return {}

    left_formula, right_formula = _get_formulas(student_number)
    left_child = left_formula(root)
    right_child = right_formula(root)

    return {
        "root": root,
        "left": gen_bin_tree(height - 1, left_child, student_number) if height > 1 else {},
        "right": gen_bin_tree(height - 1, right_child, student_number) if height > 1 else {},
    }


def _get_formulas(student_number: int) -> Tuple[Callable[[int], float], Callable[[int], float]]:
    """
    Return a pair of lambda functions defining how to compute the left and right children for a given student number.

    args:
        student_number (integer): Student number (1–18). If higher, wraps around cyclically.

    ret:
        Tuple[Callable[[int], float], Callable[[int], float]]: Two functions (left_formula, right_formula)
        that compute the left and right children given the current root.
    """
    formulas = {
        1: (lambda r: r * 2, lambda r: r + 3),
        2: (lambda r: r * 3, lambda r: r + 4),
        3: (lambda r: r + 2, lambda r: r * 3),
        4: (lambda r: r * 4, lambda r: r + 1),
        5: (lambda r: r ** 2, lambda r: r - 2),
        6: (lambda r: (r * 2) - 2, lambda r: r + 4),
        7: (lambda r: r * 3, lambda r: r - 4),
        8: (lambda r: r + r / 2, lambda r: r ** 2),
        9: (lambda r: r * 2 + 1, lambda r: 2 * r - 1),
        10: (lambda r: r * 3 + 1, lambda r: 3 * r - 1),
        11: (lambda r: r ** 2, lambda r: 2 + r ** 2),
        12: (lambda r: r ** 3, lambda r: (r * 2) - 1),
        13: (lambda r: r + 1, lambda r: r - 1),
        14: (lambda r: 2 - (r - 1), lambda r: r * 2),
        15: (lambda r: 2 * (r + 1), lambda r: 2 * (r - 1)),
        16: (lambda r: r / 2, lambda r: r * 2),
        17: (lambda r: (r - 4) ** 2, lambda r: (r + 3) * 2),
        18: (lambda r: (r - 8) * 3, lambda r: (r + 8) * 2),
    }

    actual_number = ((student_number - 1) % 18) + 1
    return formulas[actual_number]


def gen_namedtuple_tree(height: int = 5, root: int = 1, student_number: int = 1):
    """
    Alternative implementation using namedtuple instead of dictionaries.
    args:
        height (integer): Height of the tree.
        root (integer): Root value.
        student_number (integer): Student number variant.
    ret:
        namedtuple: Recursive tree node structure.
    """
    Node = namedtuple("Node", ["root", "left", "right"])

    if height <= 0:
        return None

    left_formula, right_formula = _get_formulas(student_number)
    left_child = left_formula(root)
    right_child = right_formula(root)

    return Node(
        root=root,
        left=gen_namedtuple_tree(height - 1, left_child, student_number),
        right=gen_namedtuple_tree(height - 1, right_child, student_number),
    )
