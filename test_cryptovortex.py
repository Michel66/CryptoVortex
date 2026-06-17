# test_cryptovortex.py
"""
Tests for CryptoVortex module.
"""

import unittest
from cryptovortex import CryptoVortex

class TestCryptoVortex(unittest.TestCase):
    """Test cases for CryptoVortex class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoVortex()
        self.assertIsInstance(instance, CryptoVortex)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoVortex()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
