# test_shopifyscms.py
"""
Tests for shopifyscms module.
"""

import unittest
from shopifyscms import shopifyscms

class Testshopifyscms(unittest.TestCase):
    """Test cases for shopifyscms class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = shopifyscms()
        self.assertIsInstance(instance, shopifyscms)
        
    def test_run_method(self):
        """Test the run method."""
        instance = shopifyscms()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
