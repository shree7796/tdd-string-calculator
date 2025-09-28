# String Calculator

This project implements String Calculator in Python.
It provides a function `add(numbers: str) -> int` that parses a string of numbers and returns their sum, with support for custom delimiters and error handling.

---

## Features

* Empty string returns `0`
* A single number returns that number
* Two or more comma-separated numbers return their sum
* Supports newlines (`\n`) as delimiters
* Supports custom single-character delimiters with the `//<delim>\n` syntax
  Example: `//;\n1;2` → `3`
* Raises an error if any negative numbers are provided
* Ignores numbers greater than `1000` during summation

---

## Example Usage

```python
from string_calculator import add

print(add(""))              # 0
print(add("5"))             # 5
print(add("1,2,3"))         # 6
print(add("1\n2,3"))        # 6
print(add("//;\n2;4;6"))    # 12

# Negative numbers raise an error
try:
    add("2,-4,3")
except ValueError as e:
    print(e)  # negative numbers not allowed -4
```

---

## Development

### Run Tests

```bash
pytest -v
```

### Linting & Style

This project follows [PEP 8](https://peps.python.org/pep-0008/).
You can run lint checks with:

```bash
flake8 .
```
