import unittest
from mean_var_std import calculate


class TestCalculate(unittest.TestCase):

    def test_calculate_returns_dict(self):
        """Test that calculate returns a dictionary"""
        result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
        self.assertIsInstance(result, dict)

    def test_calculate_has_all_keys(self):
        """Test that result contains all required keys"""
        result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
        expected_keys = {'mean', 'variance', 'standard deviation', 'max', 'min', 'sum'}
        self.assertEqual(set(result.keys()), expected_keys)

    def test_calculate_correct_values(self):
        """Test calculate with known values"""
        result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
        
        # Test mean
        self.assertEqual(result['mean'][0], [3.0, 4.0, 5.0])  # columns
        self.assertEqual(result['mean'][1], [1.0, 4.0, 7.0])  # rows
        self.assertAlmostEqual(result['mean'][2], 4.0)  # flattened
        
        # Test sum
        self.assertEqual(result['sum'][0], [9, 12, 15])  # columns
        self.assertEqual(result['sum'][1], [3, 12, 21])  # rows
        self.assertEqual(result['sum'][2], 36)  # flattened

    def test_calculate_invalid_input_length(self):
        """Test that calculate raises error with wrong number of elements"""
        with self.assertRaises(ValueError):
            calculate([1, 2, 3])

    def test_calculate_with_different_values(self):
        """Test calculate with different input values"""
        result = calculate([1, 2, 3, 4, 5, 6, 7, 8, 9])
        
        # Test max
        self.assertEqual(result['max'][0], [7, 8, 9])  # columns
        self.assertEqual(result['max'][1], [3, 6, 9])  # rows
        self.assertEqual(result['max'][2], 9)  # flattened
        
        # Test min
        self.assertEqual(result['min'][0], [1, 2, 3])  # columns
        self.assertEqual(result['min'][1], [1, 4, 7])  # rows
        self.assertEqual(result['min'][2], 1)  # flattened


if __name__ == '__main__':
    unittest.main()
