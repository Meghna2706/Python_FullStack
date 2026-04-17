import random
import math # Included for potential future use, not strictly needed for current task

def generate_raw_readings(num_readings=20, max_value=100):
    """Generates a list of simulated sensor readings, including potential invalid entries."""
    readings = []
    for _ in range(num_readings):
        # Simulate some valid readings
        if random.random() > 0.1: # 90% chance of a valid reading
            reading = random.uniform(0, max_value)
            readings.append(reading)
        else:
            # Simulate an invalid reading (e.g., None or a negative number)
            if random.random() > 0.5:
                readings.append(None)
            else:
                readings.append(random.uniform(-50, -1)) # Negative value
    return readings

def process_sensor_data(raw_data):
    """Processes raw sensor data: filters invalid entries, squares valid ones, and sums them."""
    
    # 1. Filter out invalid readings (None or negative values)
    # Using a lambda function with filter()
    valid_readings = list(filter(lambda r: r is not None and r >= 0, raw_data))
    
    # 2. Square the valid readings
    # Using a lambda function with map()
    squared_readings = list(map(lambda r: r**2, valid_readings))
    
    # 3. Calculate the sum of the squared readings
    # Using the built-in sum() function
    total_sum = sum(squared_readings)
    
    return total_sum, len(valid_readings), len(squared_readings)

if __name__ == "__main__":
    print("--- Sensor Data Processing Script ---")
    
    # Generate raw data
    raw_sensor_data = generate_raw_readings(num_readings=30, max_value=150)
    print(f"Generated {len(raw_sensor_data)} raw readings.")
    # print(f"Raw data sample: {raw_sensor_data[:5]}...") # Optional: print a sample
    
    # Process the data
    final_sum, num_valid, num_squared = process_sensor_data(raw_sensor_data)
    
    print(f"Processing complete.")
    print(f"Number of valid readings found: {num_valid}")
    print(f"Number of readings squared: {num_squared}")
    print(f"Sum of squared valid readings: {final_sum:.2f}")
    
    # Example of using a global variable concept (though not strictly needed here)
    # Let's imagine a global configuration for the processing threshold
    PROCESSING_THRESHOLD = 50000
    if final_sum > PROCESSING_THRESHOLD:
        print(f"ALERT: Total sum ({final_sum:.2f}) exceeds threshold ({PROCESSING_THRESHOLD})!")
    else:
        print(f"Total sum ({final_sum:.2f}) is within the acceptable range.")
