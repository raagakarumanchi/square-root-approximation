import math
import unittest

from square_root_methods import binary_search


class BinarySearchTests(unittest.TestCase):
    def test_absolute_root_error(self):
        for n in (1e-16, 1e-8, 0.125, 2, 5):
            with self.subTest(n=n):
                root, _ = binary_search(n, tolerance=1e-10)
                self.assertAlmostEqual(root, math.sqrt(n), delta=1e-10)

    def test_exact_roots(self):
        self.assertEqual(binary_search(0), (0.0, 0))
        self.assertEqual(binary_search(1), (1.0, 0))
        self.assertEqual(binary_search(0.25), (0.5, 1))

    def test_iteration_budget(self):
        self.assertEqual(binary_search(5, max_iterations=2)[1], 2)

    def test_negative_input(self):
        with self.assertRaises(ValueError):
            binary_search(-1)
