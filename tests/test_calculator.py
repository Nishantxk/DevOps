"""
Unit tests for Calculator application
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

import pytest
from calculator import Calculator


class TestCalculator:
    """Test cases for Calculator class"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.calc = Calculator()
    
    def test_add(self):
        """Test addition operation"""
        assert self.calc.add(2, 3) == 5
        assert self.calc.add(-1, 1) == 0
        assert self.calc.add(0, 0) == 0
    
    def test_subtract(self):
        """Test subtraction operation"""
        assert self.calc.subtract(5, 3) == 2
        assert self.calc.subtract(10, 15) == -5
        assert self.calc.subtract(0, 0) == 0
    
    def test_multiply(self):
        """Test multiplication operation"""
        assert self.calc.multiply(4, 5) == 20
        assert self.calc.multiply(-2, 3) == -6
        assert self.calc.multiply(0, 100) == 0
    
    def test_divide(self):
        """Test division operation"""
        assert self.calc.divide(10, 2) == 5
        assert self.calc.divide(9, 3) == 3
        assert self.calc.divide(7, 2) == 3.5
    
    def test_divide_by_zero(self):
        """Test division by zero raises exception"""
        with pytest.raises(ValueError, match="Cannot divide by zero!"):
            self.calc.divide(10, 0)
    
    def test_power(self):
        """Test power operation"""
        assert self.calc.power(2, 3) == 8
        assert self.calc.power(5, 2) == 25
        assert self.calc.power(10, 0) == 1
