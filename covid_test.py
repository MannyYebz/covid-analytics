import unittest
import pandas as pd
from covid_analysis import load_data, calculate_metrics, get_insights

class TestCovidAnalysis(unittest.TestCase):
    
    def setUp(self):
        self.df = load_data()
        self.monthly, self.monthly_deaths, self.death_rate = calculate_metrics(self.df)

    def test_load_data(self):
        self.assertIsInstance(self.df, pd.DataFrame)
        self.assertIn("cases", self.df.columns)
        self.assertIn('deaths',self.df.columns)

    def test_data_not_empty(self):
        self.assertGreater(len(self.df), 0)

    def test_calculate_metrics(self):
        self.assertIn('7_day_average', self.df.columns)
        self.assertEqual(len(self.monthly),12)
        self.assertEqual(len(self.death_rate),12)

    def test_death_rate_is_percentage(self):
        self.assertTrue((self.death_rate >= 0).all())
        self.assertTrue((self.death_rate <= 100).all())


if __name__ == '__main__':
    unittest.main()
        
