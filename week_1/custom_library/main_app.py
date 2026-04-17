# main_app.py

# Import the entire module
import string_utils

# Import specific functions from the module
from string_utils import reverse_string, count_vowels

# Import the module with an alias
import string_utils as su

# --- Using the imported functions and variables ---

my_string = "python programming is fun"

# Using capitalize_first_letter via the module name
capitalized_string = string_utils.capitalize_first_letter(my_string)
print(f"Original: {my_string}")
print(f"Capitalized: {capitalized_string}")

# Using reverse_string directly (imported with 'from ... import ...')
reversed_str = reverse_string(my_string)
print(f"Reversed: {reversed_str}")

# Using count_vowels directly
vowel_count = count_vowels(my_string)
print(f"Vowel count: {vowel_count}")

# Using the module alias 'su'
print(f"Using alias: {su.capitalize_first_letter('hello')}")

# Using the module variable
print(f"Default greeting from module: {string_utils.DEFAULT_GREETING}")

# Example of using the module's docstring
print("--- Module Docstring ---")
print(string_utils.__doc__)

print("--- Function Docstrings ---")
print(f"Docstring for capitalize_first_letter: {string_utils.capitalize_first_letter.__doc__}")
