import unittest
from tabulation import Tabulation


class TestTabulation(unittest.TestCase):

    def setUp(self):
        self.tabulation = Tabulation()

    def test_function_0(self):
        self.assertAlmostEqual(
            self.tabulation.calculate_function(0),
            0.5, places=7
        )

    def test_function_460(self):
        self.assertAlmostEqual(
            self.tabulation.calculate_function(2.3),
            1.3023255814, places=7
        )

    def test_function_500(self):
        self.assertAlmostEqual(
            self.tabulation.calculate_function(2.5),
            1.3100281625, places=7
        )

    def test_steps(self):
        self.assertEqual(
            self.tabulation.calculate_steps(0, 2.5, 0.005),
            501
        )

    def test_x_values(self):
        x = self.tabulation.create_x_values(0, 2.5, 0.005)

        self.assertEqual(len(x), 501)
        self.assertEqual(x[0], 0)
        self.assertEqual(x[460], 2.3)
        self.assertEqual(x[500], 2.5)

    def test_y_values(self):
        x = self.tabulation.create_x_values(0, 2.5, 0.005)
        y = self.tabulation.calculate_y_values(x)

        self.assertEqual(len(y), 501)
        self.assertAlmostEqual(y[0], 0.5, places=7)
        self.assertAlmostEqual(y[460], 1.3023255814, places=7)
        self.assertAlmostEqual(y[500], 1.3100281625, places=7)

    def test_max_index(self):
        x = self.tabulation.create_x_values(0, 2.5, 0.005)
        y = self.tabulation.calculate_y_values(x)

        self.assertEqual(self.tabulation.find_max_index(y), 461)

    def test_min_index(self):
        x = self.tabulation.create_x_values(0, 2.5, 0.005)
        y = self.tabulation.calculate_y_values(x)

        self.assertEqual(self.tabulation.find_min_index(y), 0)

    def test_sum(self):
        x = self.tabulation.create_x_values(0, 2.5, 0.005)
        y = self.tabulation.calculate_y_values(x)

        self.assertAlmostEqual(
            self.tabulation.calculate_sum(y),
            514.7412350472, places=7
        )
