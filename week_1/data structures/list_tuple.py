# --- List Manipulation --- 

# 1. Create a list of your favorite programming languages
# Replace with your actual favorite languages
favorite_languages = ["Python", "JavaScript", "Java", "C++"]
print(f"Initial favorite languages: {favorite_languages}")

# 2. Add a new language to the end of the list
new_language_end = "Go"
favorite_languages.append(new_language_end)
print(f"After appending '{new_language_end}': {favorite_languages}")

# 3. Insert another language at the beginning of the list
new_language_start = "Rust"
favorite_languages.insert(0, new_language_start)
print(f"After inserting '{new_language_start}' at the beginning: {favorite_languages}")

# 4. Remove one of the languages from the list
language_to_remove = "Java"

# Check if the language exists before trying to remove it to avoid errors
if language_to_remove in favorite_languages:
    favorite_languages.remove(language_to_remove)
    print(f"After removing '{language_to_remove}': {favorite_languages}")
else:
    print(f"'{language_to_remove}' not found in the list.")

# --- Tuple Manipulation --- 

# 5. Create a tuple representing your birth date (day, month, year)
# Replace with your actual birth date
birth_date_tuple = (15, 7, 1995)
print(f"My birth date tuple: {birth_date_tuple}")

# 6. Attempt to change one of the elements in the birth date tuple
print("Attempting to change the day...")
try:
    birth_date_tuple[0] = 16 # This line will cause a TypeError
except TypeError as e:
    print(f"Caught expected error: {e}")

# 7. Create a new tuple with a corrected birth date (e.g., if you wanted to change the day)
# We create a new tuple by slicing and concatenating
corrected_birth_date_tuple = (16,) + birth_date_tuple[1:] # Creates a new tuple (16, 7, 1995)
print(f"Corrected birth date tuple: {corrected_birth_date_tuple}")

# --- Scenario Identification --- 

# 8. Identify scenarios where a list would be better than a tuple, and vice-versa.

print("--- Scenario Identification ---")

# Scenario 1: A list is better
print("Scenario: Managing a dynamic list of items in a shopping cart.")
print("Reasoning: The number of items in a shopping cart changes frequently (adding/removing items). Lists are mutable and support efficient addition/removal operations.")

# Scenario 2: A tuple is better
print("Scenario: Storing the RGB color values for a specific UI element that does not change.")
print("Reasoning: RGB values (e.g., (255, 0, 128)) are typically fixed for a given element. Tuples ensure these values are not accidentally modified, providing data integrity.")

# Scenario 3: A tuple is better (for dictionary keys)
print("Scenario: Using coordinates (latitude, longitude) as keys in a dictionary to store weather data for specific locations.")
print("Reasoning: Coordinates are immutable and can be used as dictionary keys. Lists cannot be used as dictionary keys because they are mutable.")

# Example demonstrating tuple as dictionary key
weather_data = {}
location_point = (34.0522, -118.2437) # Tuple of coordinates
weather_data[location_point] = "Sunny, 75°F"

print(f"Weather data for {location_point}: {weather_data[location_point]}")

# This would fail:
# invalid_key_list = [34.0522, -118.2437]
# weather_data[invalid_key_list] = "Error"