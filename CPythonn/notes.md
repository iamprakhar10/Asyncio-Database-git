# 1. How are variables stored in CPython?
Consider this Python code:
name = "Prakhar"
age = 26

When you execute this program, CPython has to maintain two things:
- The actual objects containing the values.
- Information about which variable name refers to which object.
At the module level (outside functions), CPython uses a dictionary called the *global namespace* to maintain these associations

              GLOBAL NAMESPACE
             (Python dictionary)

             Key          Value
          ┌─────────┬────────────┐
          │ "name"  │  0x2000    │
          ├─────────┼────────────┤
          │ "age"   │  0x3000    │
          └─────────┴────────────┘

              OBJECTS IN MEMORY

          Address: 0x2000
          ┌─────────────────────┐
          │ Type: str           │
          │ Length: 7           │
          │ Value: "Prakhar"    │
          │ Other metadata      │
          └─────────────────────┘

          Address: 0x3000
          ┌─────────────────────┐
          │ Type: int           │
          │ Value: 26           │
          │ Other metadata      │
          └─────────────────────┘

The addresses are illustrative. Internally, the dictionary also holds references to the string objects representing its keys.

So yes, the variable name "name" itself exists as a string object in memory at the module level.          

>>> import numpy as np
>>> name = 'prakhar'
>>> age=26
>>> globals()
{'__name__': '__main__', '__doc__': None, '__package__': None, '__loader__': None, '__spec__': None, '__builtins__': <module 'builtins' (built-in)>, 'np': <module 'numpy' from '/Users/prakharsingh/Desktop/Asyncio_database_Git/.venv/lib/python3.14/site-packages/numpy/__init__.py'>, 'name': 'prakhar', 'age': 26}