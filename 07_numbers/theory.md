# 07: Numbers in Depth

## Expressions and operator precedence

Python evaluates expressions according to operator precedence. Use parentheses
to make the intended order clear or to change it:

```python
5 + 4 * 3      # 17: multiplication happens first
(5 + 4) * 3    # 27: parentheses make addition happen first
```

Compatible numeric types can be used together:

```python
40 + 2.23  # 42.23
```

Operations on incompatible types raise a `TypeError`:

```python
"python" + 4  # TypeError
```

The behavior of an operator can depend on the operand types. For example, `+`
adds numbers and concatenates strings:

```python
2 + 3                   # 5
"chai" + "code"         # "chaicode"
```

This type-dependent behavior is called **operator overloading**.

## Chained comparisons

Comparisons can be chained. A chained comparison checks each adjacent pair:

```python
x < y < z
```

This is equivalent to `x < y and y < z`. For example:

```python
1 == 2 < 3
```

is equivalent to `1 == 2 and 2 < 3`, so it evaluates to `False`.

## String representations

- `repr(value)` returns a representation intended to be useful for debugging.
  For strings, this usually includes quotes.
- `str(value)` returns a human-readable string form.
- `print(value)` writes the human-readable form to standard output, followed
  by a newline.

```python
value = "chai"

repr(value)  # "'chai'"
str(value)   # "chai"
print(value) # displays: chai
```

## Useful functions from `math`

The `math` module provides functions for common numeric operations:

```python
import math

math.floor(3.5)  # 3: greatest integer less than or equal to 3.5
math.floor(-3.5) # -4
math.trunc(3.5)  # 3: removes the fractional part
math.trunc(-3.5) # -3: truncates toward zero
```

## Complex numbers

Python represents the imaginary unit with `j`. Operator precedence still
applies, so parentheses can change the result:

```python
2 + 1j * 3      # (2+3j)
(2 + 1j) * 3    # (6+3j)
```

## Integer literals in other bases

Prefix integer literals to write values in bases other than decimal:

| Base | Prefix | Example | Decimal value |
| --- | --- | --- | ---: |
| Binary | `0b` | `0b1100` | 12 |
| Octal | `0o` | `0o20` | 16 |
| Hexadecimal | `0x` | `0x20` | 32 |

The `bin()`, `oct()`, and `hex()` built-in functions return string
representations of integers in those bases:

```python
bin(12)  # "0b1100"
oct(16)  # "0o20"
hex(32)  # "0x20"
```

## Bitwise operators

Bitwise operators work on the binary digits of integers:

| Operator | Meaning |
| --- | --- |
| `&` | Bitwise AND |
| `|` | Bitwise OR |
| `^` | Bitwise XOR |
| `~` | Bitwise NOT |
| `<<` | Left shift |
| `>>` | Right shift |

## Random values

The `random` module provides functions for selecting or rearranging values:

```python
import random

random.random()        # Float in the range [0.0, 1.0)
random.randint(1, 6)   # Integer from 1 through 6, inclusive
random.choice(["a", "b", "c"])  # Selects one item

items = [1, 2, 3]
random.shuffle(items)  # Shuffles the list in place; returns None
```

## Empty sets

Use `set()` to create an empty set. Empty braces create an empty dictionary:

```python
empty_set = set()
empty_dict = {}
```
