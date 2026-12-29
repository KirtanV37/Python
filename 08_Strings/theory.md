# 08: Strings in Python

Strings are immutable in Python.

## Slicing

Use the following slice syntax:

```python
text[start:stop]
text[start:stop:step]
```

- `start`: Index where the slice begins.
- `stop`: Index where the slice ends. It is exclusive.
- `step`: Interval between selected indices.

```python
text = "Python"

text[0:3]   # "Pyt"
text[0:6:2] # "Pto"
text[::-1]  # "nohtyP"
```

## String methods

Common built-in string methods:

- `lower()`: Converts text to lowercase.
- `upper()`: Converts text to uppercase.
- `strip()`: Removes whitespace from both ends.
- `replace(old, new)`: Replaces text.
- `split(separator)`: Splits text into a list.
- `find(substring)`: Returns the substring's first index, or `-1` when absent.
- `count(substring)`: Counts substring occurrences.
- `format(...)`: Inserts values into placeholders.
- `join(iterable)`: Joins elements with the string as separator.
- `len(value)`: Returns the string length.

## String literals

- R-string: Raw string. It does not process escape sequences.
- f-string: Formatted string. It inserts expressions and values.

```python
raw = r"C:\Users\Ishan"
name = "Python"
formatted = f"Welcome to {name}"
```