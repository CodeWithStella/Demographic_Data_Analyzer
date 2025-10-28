import unittest
import demographic_data_analyzer

class DemographicDataAnalyzerTest(unittest.TestCase):
    def test_calculations(self):
        result = demographic_data_analyzer.calculate_demographic_data(False)
        self.assertIsInstance(result, dict)
        self.assertIn('average_age_men', result)
        self.assertIn('percentage_bachelors', result)

if __name__ == "__main__":
    unittest.main()
