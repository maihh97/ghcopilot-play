"""
Exercise 3: Test Generation

Instructions:
1. Import the Calculator class (Copilot will help with the import)
2. Let Copilot generate test methods based on test names
3. Try asking Copilot Chat to generate tests: select the class and use /tests
4. Open Chat to ask how to run the tests with pytest
"""
import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "02-function-implementation-python"))
from calculator import Calculator

class TestCalculator:
    """Test cases for Calculator class - let Copilot generate these!"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.calculator = Calculator()
    
    def test_add_positive_numbers(self):
        """Test adding two positive numbers"""
        result = self.calculator.add(5, 3)
        assert result == 8
        assert self.calculator.add(10, 20) == 30     
        
    
    def test_add_negative_numbers(self):
        """Test adding negative numbers"""
        result = self.calculator.add(-5, -3)
        assert result == -8
        assert self.calculator.add(-10, 5) == -5
        assert self.calculator.add(10, -5) == 5
    
    def test_subtract_larger_from_smaller(self):
        """Test subtracting larger number from smaller"""
        result = self.calculator.subtract(5, 10)
        assert result == -5
        assert self.calculator.subtract(3, 8) == -5
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero"""
        result = self.calculator.multiply(5, 0)
        assert result == 0
        assert self.calculator.multiply(0, 10) == 0
        assert self.calculator.multiply(0, 0) == 0
    
    def test_divide_normal_case(self):
        """Test normal division"""
        result = self.calculator.divide(10, 2)
        assert result == 5
        assert self.calculator.divide(9, 3) == 3
        assert self.calculator.divide(7, 2) == 3.5
    
    def test_divide_by_zero_raises_error(self):
        """Test that dividing by zero raises ValueError"""
        with pytest.raises(ValueError):
            self.calculator.divide(10, 0)
        with pytest.raises(ValueError):
            self.calculator.divide(0, 0)
    
    def test_power_positive_exponent(self):
        """Test power with positive exponent"""
        result = self.calculator.power(2, 3)
        assert result == 8
        assert self.calculator.power(5, 2) == 25
        assert self.calculator.power(10, 0) == 1
    
    def test_square_root_positive_number(self):
        """Test square root of positive number"""
        result = self.calculator.square_root(9)
        assert result == 3
        assert self.calculator.square_root(16) == 4
        assert self.calculator.square_root(25) == 5
    
    def test_square_root_negative_raises_error(self):
        """Test that square root of negative raises ValueError"""
        with pytest.raises(ValueError):
            self.calculator.square_root(-1)
        with pytest.raises(ValueError):
            self.calculator.square_root(-25)
    
    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers"""
        assert self.calculator.multiply(3, 4) == 12
        assert self.calculator.multiply(7, 6) == 42
    
    def test_multiply_negative_numbers(self):
        """Test multiplying negative numbers"""
        assert self.calculator.multiply(-3, -4) == 12
        assert self.calculator.multiply(-5, 3) == -15
        assert self.calculator.multiply(5, -3) == -15
    
    def test_power_negative_exponent(self):
        """Test power with negative exponent"""
        result = self.calculator.power(2, -1)
        assert result == 0.5
        assert self.calculator.power(10, -2) == 0.01
    
    def test_square_root_zero(self):
        """Test square root of zero"""
        result = self.calculator.square_root(0)
        assert result == 0
