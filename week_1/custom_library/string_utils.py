# string_utils.py

"""A simple module for string utility functions."""

def capitalize_first_letter(text):
    """Capitalizes the first letter of a string."""
    if not text:
        return ""
    return text[0].upper() + text[1:]

def reverse_string(text):
    """Reverses a given string."""
    return text[::-1]

def count_vowels(text):
    """Counts the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# You can also define variables in a module
DEFAULT_GREETING = "Hello"