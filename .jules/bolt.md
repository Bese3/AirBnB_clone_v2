## 2024-06-25 - Prefer direct attribute access for class name
**Learning:** In Python, directly accessing an object's class name via `__class__.__name__` is significantly faster than using string manipulation on `type(obj)` (e.g. `str(type(obj)).split('.')[-1]`) or invoking full object serialization (like calling a custom `to_dict()` just to read the class name).
**Action:** When needing a model's class name, always use `obj.__class__.__name__` instead of parsing string representations or serializing the entire object.
