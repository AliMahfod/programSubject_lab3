import unittest
from binary_tree import gen_bin_tree, gen_namedtuple_tree


class TestBinaryTree(unittest.TestCase):

    def test_default_parameters(self):
        tree = gen_bin_tree()
        self.assertIn("root", tree)
        self.assertEqual(tree["root"], 1)

    def test_custom_height_and_root(self):
        tree = gen_bin_tree(height=2, root=5)
        self.assertEqual(tree["root"], 5)
        self.assertIn("left", tree)
        self.assertIn("right", tree)

    def test_height_zero_returns_empty(self):
        tree = gen_bin_tree(height=0, root=10)
        self.assertEqual(tree, {})

    def test_height_one_has_no_children(self):
        tree = gen_bin_tree(height=1, root=7)
        self.assertEqual(tree["left"], {})
        self.assertEqual(tree["right"], {})

    def test_formula_application_variant1(self):
        tree = gen_bin_tree(height=2, root=2, student_number=1)
        self.assertEqual(tree["left"]["root"], 4) 
        self.assertEqual(tree["right"]["root"], 5)  

    def test_all_student_variants(self):
        for i in range(1, 19):
            tree = gen_bin_tree(height=2, root=3, student_number=i)
            self.assertIn("root", tree)
            self.assertIn("left", tree)
            self.assertIn("right", tree)

    def test_namedtuple_tree_structure(self):
        tree = gen_namedtuple_tree(height=2, root=1, student_number=1)
        self.assertEqual(tree.root, 1)
        self.assertIsNotNone(tree.left)
        self.assertIsNotNone(tree.right)


if __name__ == "__main__":
    unittest.main(argv=[""], verbosity=2, exit=False)
