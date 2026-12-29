# 11: Tuples in Python

Tuple is an immutable sequence used to store ordered values.

## Creating tuples

```python
empty_tuple = ()
number_tuple = (1, 2, 3)
mixed_tuple = ("Python", 3.11, True)

# One-element tuple requires a trailing comma
single_tuple = (42,)
```

Parentheses are optional for tuple assignment:

```python
coordinates = 10, 20
```

## Accessing values

Tuple items use zero-based indexes.

```python
languages = ("Python", "JavaScript", "Go")

languages[0]   # "Python"
languages[-1]  # "Go"
```

## Slicing

Tuples support the same slicing syntax as strings and lists.

```python
numbers = (0, 1, 2, 3, 4)

numbers[1:4]   # (1, 2, 3)
numbers[::2]   # (0, 2, 4)
numbers[::-1]  # (4, 3, 2, 1, 0)
```

## Immutability

Tuple values cannot be changed after creation.

```python
numbers = (1, 2, 3)
# numbers[0] = 10  # TypeError
```

You can create a new tuple instead:

```python
new_numbers = (10,) + numbers[1:]
# (10, 2, 3)
```

## Tuple unpacking

Assign tuple items to separate variables:

```python
coordinates = (10, 20)
x, y = coordinates

# x: 10
# y: 20
```

Use `*` to collect remaining values:

```python
first, *rest = (1, 2, 3, 4)

# first: 1
# rest: [2, 3, 4]
```

## Common operations

```python
numbers = (1, 2, 2, 3)

len(numbers)       # 4
numbers.count(2)   # 2
numbers.index(3)   # 3
2 in numbers       # True
```

Tuples can be concatenated and repeated:

```python
(1, 2) + (3, 4)  # (1, 2, 3, 4)
("Hi",) * 3      # ("Hi", "Hi", "Hi")
```

