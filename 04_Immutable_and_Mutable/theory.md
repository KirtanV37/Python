# 04: Mutable and Immutable Data Types

## Data Type Categories

### Immutable

Immutable objects cannot be changed after creation:

- `int`
- `float`
- `bool`
- `str`
- `tuple`
- `frozenset`
- `bytes`
- `None`

### Mutable

Mutable objects can be changed after creation:

- `list`
- `set`
- `dict`
- `bytearray`
- Arrays from the `array` module

## Variables and References

A variable does not store a value directly. It holds a reference to an object.

```python
username = "python"
```

Here, `username` refers to the string object `"python"`. Assigning a new value moves the reference to another object:

```python
username = "python"
username = "django"
```

If no variables refer to the old object, Python's memory manager may reclaim that object.

## Immutable Objects

For immutable objects, reassignment creates a new object. The variable label moves to the new object.

```python
x = 10
y = x

x = 15

print(x)  # 15
print(y)  # 10
```

Here, `x` and `y` initially refer to the same value. Reassigning `x` does not change `y` because `10` is immutable.

## Mutable Objects

For mutable objects, changing the object updates its existing contents. Other variables referring to that same object see the change.

```python
x = [1, 2, 3, 4, 5]
y = x

x[0] = 99

print(x)  # [99, 2, 3, 4, 5]
print(y)  # [99, 2, 3, 4, 5]
```

Both `x` and `y` refer to the same list. Changing the list through `x` also changes what `y` sees.

## Key Rules

### 1. Reassignment is not mutation

```python
x = 10
x = 15
```

The assignment `x = 15` does not alter the integer `10`. Python creates or retrieves the integer `15` and moves `x` to that object.

If `y = x` was run earlier, `y` still refers to the previous object.

### 2. Aliasing versus reassignment

When two variables refer to the same mutable object, they are aliases:

```python
a = [1, 2, 3]
b = a

a[0] = 99
print(b)  # [99, 2, 3]
```

Mutating the shared object changes both variables.

Reassigning one variable does not change the other variable:

```python
a = [1, 2, 3]
b = a

a = [4, 5, 6]

print(a)  # [4, 5, 6]
print(b)  # [1, 2, 3]
```

Here, `a` receives a new list object. Assigning it does not mutate the list referenced by `b`.

### 3. An immutable container can contain mutable objects

A tuple cannot replace or remove its elements, but a mutable object inside it can change:

```python
my_tuple = ([1, 2], "chai")

my_tuple[0].append(3)

print(my_tuple)  # ([1, 2, 3], "chai")
```

The tuple still contains the same list object. Only the list's contents changed.

### 4. Compare values with `==` and identity with `is`

Use `==` to compare values:

```python
[1, 2] == [1, 2]  # True
```

Use `is` to check whether two variables refer to the same object:

```python
a = [1, 2]
b = [1, 2]

print(a == b)  # True: equal values
print(a is b)  # False: different objects
print(id(a))
print(id(b))

```