## 2024-05-24 - [Optimize class name string extraction]
**Learning:** [Using `(str(type(self)).split('.')[-1]).split('\'')[0]` to extract a class name is ~20x slower (0.9s vs 0.04s for 1M iterations) than using the built-in attribute `self.__class__.__name__` due to unnecessary string allocations, splitting, and list generation.]
**Action:** [Always use `__class__.__name__` when the class name of an instance is needed instead of parsing `str(type())`.]
