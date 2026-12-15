# 02: Python's Inner Working

## Running a Python File

```powershell
python hello.py
```

When Python runs a source file, it:

1. Reads the Python source code.
2. Compiles it into bytecode.
3. Sends the bytecode to the Python Virtual Machine (PVM).
4. The PVM executes the bytecode and displays the program output.

## Bytecode

Bytecode is Python's intermediate, low-level representation of source code.

- It is stored in compiled files with the `.pyc` extension.
- It is platform-independent.
- It is not machine code.
- The Python interpreter must execute bytecode using the PVM.

## `__pycache__`

Python stores reusable `.pyc` files in a `__pycache__` directory.

This cache is commonly used for imported modules. A top-level script such as `python hello.py` generally is not cached as a `.pyc` file.

## Python Virtual Machine (PVM)

The Python Virtual Machine is the runtime engine that executes Python bytecode.

- It is also known as the Python interpreter.
- It reads bytecode instructions one at a time.
- It executes those instructions at runtime.

The PVM provides a runtime similar to JavaScript engines such as V8, but it executes Python bytecode instead of JavaScript code.