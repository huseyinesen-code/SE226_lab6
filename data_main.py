from data_package import (
    remove_duplicates,
    strip_whitespaces,
    calculate_mean,
    find_maximum,
    find_minimum,
)
 
raw_input = input(
    'Enter a comma-separated list of numbers (e.g., 12, 5, 12, 8 , 21): '
)
 
tokens = raw_input.split(",")
tokens = strip_whitespaces(tokens)
 
try:
    numbers = [float(t) for t in tokens]
except ValueError:
    print("Data Error: Please make sure you only enter numbers separated by commas.")
    exit(1)
 
cleaned = remove_duplicates(numbers)
 
print(f"Cleaned and unique data: {cleaned}")
print("-" * 20)
print(f"Mean:    {calculate_mean(cleaned):.2f}")
print(f"Maximum: {find_maximum(cleaned)}")
print(f"Minimum: {find_minimum(cleaned)}")