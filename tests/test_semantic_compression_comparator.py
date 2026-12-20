import unittest

import semantic_compression_comparator as comparator


class RepeatedSemanticCompressionTests(unittest.TestCase):
    def test_encoder_and_decoder_are_normalized(self):
        for x in comparator.X:
            self.assertAlmostEqual(sum(comparator.Q[x]), 1.0)
        for z in comparator.Z:
            self.assertAlmostEqual(sum(comparator.G[z]), 1.0)

    def test_stochastic_operator_has_full_positive_support(self):
        transition = comparator.transition()
        self.assertTrue(all(value > 0 for row in transition for value in row))
        for distribution in comparator.stochastic(12)[1:]:
            self.assertTrue(all(value > 0 for value in distribution))
            self.assertAlmostEqual(sum(distribution), 1.0, places=12)

    def test_map_map_operator_is_many_to_one(self):
        self.assertEqual(
            {x: comparator.map_map(x) for x in comparator.X},
            {"A": "A", "B": "A", "C": "D", "D": "D"},
        )

    def test_restorage_drift_example_demonstrates_delayed_removal(self):
        result = comparator.restorage_drift()
        self.assertEqual(result["B_post_initial_removal_support"], [
            "A", "B", "C", "D"])
        self.assertEqual(result["direct_removals"], [
            {"candidate": "D", "cycle": 2}
        ])
        self.assertEqual([entry["cycle"] for entry in result["history"]
                          if entry["removed"]], [2])
        self.assertIn("D", result["history"][0]["active"])
        self.assertIn("D", result["history"][1]["active"])
        self.assertNotIn("D", result["history"][2]["active"])
        self.assertEqual(result["terminal_support"], ["A", "B", "C"])
        self.assertEqual(result["analytic_terminal_support"], ["A", "B", "C"])


if __name__ == "__main__":
    unittest.main()
