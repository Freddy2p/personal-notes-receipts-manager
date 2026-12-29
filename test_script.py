from validation import get_non_empty_input, get_valid_amount
from unittest.mock import patch

print("Testing input validation...")

print("Test script is running successfully!")

with patch("builtins.input", side_effect=["", "Freddy"]):
    result = get_non_empty_input("Enter your name: ")

assert result == "Freddy", "Input validation test failed!"

print("Empty input validation test passed!")

with patch("builtins.input", side_effect=["abc", "5000"]):
    amount = get_valid_amount()

assert amount == 5000, "Amount validation test failed!"

print("Receipt amount validation test passed!")

with patch("builtins.input", side_effect=["0", "-500", "2500"]):
    amount = get_valid_amount()

assert amount == 2500, "Zero or negative amount test failed!"

print("Zero and negative amount test passed!")