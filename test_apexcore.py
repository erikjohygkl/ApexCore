# test_apexcore.py
"""
Tests for ApexCore module.
"""

import unittest
from apexcore import ApexCore

class TestApexCore(unittest.TestCase):
    """Test cases for ApexCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ApexCore()
        self.assertIsInstance(instance, ApexCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ApexCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
