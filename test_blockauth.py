# test_blockauth.py
"""
Tests for BlockAuth module.
"""

import unittest
from blockauth import BlockAuth

class TestBlockAuth(unittest.TestCase):
    """Test cases for BlockAuth class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockAuth()
        self.assertIsInstance(instance, BlockAuth)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockAuth()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
