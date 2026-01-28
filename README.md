# Mean-Variance-Standard-Deviation-Calculator

A Python utility that calculates statistical measures (mean, variance, standard deviation, max, min, and sum) for a 3×3 matrix using NumPy.

## Features

- Converts a list of 9 numbers into a 3×3 matrix
- Calculates statistics along rows, columns, and for the entire flattened matrix
- Returns results as a dictionary for easy access
- Input validation to ensure exactly 9 elements

## Installation

### Requirements
- Python 3.6+
- NumPy

### Setup

Install dependencies:
```bash
pip install numpy
```

## Usage

### Basic Example

```python
from mean_var_std import calculate

# Create a list of 9 numbers
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8]

# Calculate statistics
result = calculate(numbers)

# Access results
print(result['mean'])        # [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
print(result['sum'])         # [[9, 12, 15], [3, 12, 21], 36]
print(result['variance'])    # [[6.0, 6.0, 6.0], [0.67, 0.67, 0.67], 6.67]
```

### Return Value

The function returns a dictionary with the following keys:
- `mean`
- `variance`
- `standard deviation`
- `max`
- `min`
- `sum`

Each key contains a list with three elements:
1. **[0]** - Statistics along columns (axis=0)
2. **[1]** - Statistics along rows (axis=1)
3. **[2]** - Statistics for the flattened matrix

## Testing

Run the unit tests:

```bash
python3 main.py
```

### Test Coverage

Tests verify:
- Return type (dictionary)
- All required keys are present
- Correct calculations for various inputs
- Input validation (exactly 9 elements required)
- Behavior with different number ranges

## File Structure

```
.
├── mean_var_std.py    # Main function implementation
├── main.py            # Test runner
├── test_module.py     # Unit tests
└── README.md          # This file
```

## Example Output

For input `[0, 1, 2, 3, 4, 5, 6, 7, 8]` (represents a 3×3 matrix):

```
Matrix:
[[0 1 2]
 [3 4 5]
 [6 7 8]]

mean:     [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
variance: [[6.0, 6.0, 6.0], [0.67, 0.67, 0.67], 6.67]
std dev:  [[2.45, 2.45, 2.45], [0.82, 0.82, 0.82], 2.58]
max:      [[6, 7, 8], [2, 5, 8], 8]
min:      [[0, 1, 2], [0, 3, 6], 0]
sum:      [[9, 12, 15], [3, 12, 21], 36]
```

## Error Handling

The function raises a `ValueError` if the input list does not contain exactly 9 elements:

```python
try:
    calculate([1, 2, 3])  # Only 3 elements
except ValueError as e:
    print(e)  # "List must contain nine numbers."
```

## License

This project is open source.