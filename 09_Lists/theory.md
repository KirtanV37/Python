# 09: Lists in Python

Lists are ordered, mutable collections. They can store values of different data types.

## Creating and accessing lists

```python
tea_varieties = ["Masala", "Herbal", "Green", "Oolong"]

print(tea_varieties)
print(tea_varieties[0])  # Masala
```

## Slicing and updating lists

Slice syntax: `list[start:stop]`. The `stop` index is excluded.

```python
# Replace the element at index 1
tea_varieties[1:2] = ["White"]
print(tea_varieties)

# Replace a slice
tea_varieties[1:6] = ["white"]
print(tea_varieties)

# Select elements from index 1 up to, but not including, index 3
print(tea_varieties[1:3])

# Replace multiple elements
tea_varieties[1:4] = ["A", "B"]
print(tea_varieties)

# Insert elements at index 1
tea_varieties[1:1] = ["test", "test"]
print(tea_varieties)

# Remove elements in the slice
tea_varieties[1:3] = []
print(tea_varieties)
```

## Looping through a list

```python
for tea in tea_varieties:
    print(tea, end="-")
```

## Checking membership

```python
if "Oolong" in tea_varieties:
    print("Yes")
else:
    print("No")
```

## Copying a list

Use `copy()` to create a new list with the same values.

```python
tea_varieties_copy = tea_varieties.copy()

print(tea_varieties_copy == tea_varieties)
print(tea_varieties_copy is tea_varieties)
```

- `==` compares list values.
- `is` compares object identity.
- `copy()` creates a new list object.

## List methods

Common list methods:

- `append(value)` adds a value to the end.
- `insert(index, value)` inserts a value at an index.
- `remove(value)` removes the first matching value.
- `pop(index)` removes and returns an element.
- `copy()` creates a shallow copy.

## List comprehension

List comprehension creates a list in one expression.

```python
print(range(10))
print(range(1, 10))

squared_numbers = [number ** 2 for number in range(1, 10)]
print(squared_numbers)
```