import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from metrics import calculate_batting_average, calculate_value_score
from ranking import build_player_lookup, get_top_undervalued, lookup_player


class TestMetricsAndRanking(unittest.TestCase):
    
    # Test that batting average calculation can handle zero ABs
    def test_calculate_batting_average(self):
        
        # Create data for testing:
        df = pd.DataFrame(
            {
                "h": [25, 0],
                "ab": [100, 0],
            }
        )

        # Run function on test data
        result = calculate_batting_average(df)

        # Assert that ba of player 1 (25/100) == 0.25, and 0/0 = 0
        self.assertEqual(result.loc[0, "ba"], 0.25)
        self.assertEqual(result.loc[1, "ba"], 0)

    def test_calculate_value_score(self):
        # Sample data
        df = pd.DataFrame(
            {
                "salary": [1_000_000, 0, 2_000_000],
                "ab": [100, 100, 20],
                "ops": [0.8, 0.9, 0.7],
                "iso": [0.2, 0.3, 0.1],
                "bb_rate": [0.1, 0.2, 0.05],
                "so_rate": [0.2, 0.1, 0.3],
                "babip": [0.3, 0.4, 0.2],
            }
        )

        # Run function on test df
        result = calculate_value_score(df)

        # Assertions
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["salary"], 1_000_000)
        self.assertGreater(result.iloc[0]["value_score"], 0)

    def test_get_top_undervalued(self):
        
        df = pd.DataFrame(
            {
                "name": ["Player A", "Player B", "Player C", "Player D"],
                "label": ["Undervalued", "Fair", "Undervalued", "Undervalued"],
                "value_score": [0.30, 0.90, 0.80, 0.50],
            }
        )

        result = get_top_undervalued(df, n=2)

        self.assertEqual(list(result["name"]), ["Player C", "Player D"])
        self.assertEqual(list(result["value_score"]), [0.80, 0.50])

    def test_lookup_player(self):
        df = pd.DataFrame(
            {
                "name": ["Alex Smith", "Alex Smith", "Jordan Lee"],
                "year": [2014, 2015, 2015],
                "value_score": [0.2, 0.3, 0.4],
            }
        )

        lookup = build_player_lookup(df)
        
        # Assert that lookup_player is case insensitive
        result = lookup_player(lookup, "aLeX sMiTh")

        self.assertIsNotNone(result)
        self.assertEqual(list(result["year"]), [2014, 2015])


if __name__ == "__main__":
    unittest.main()
