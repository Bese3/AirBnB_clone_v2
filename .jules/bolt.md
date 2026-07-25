## 2024-05-18 - [Optimization of `FileStorage.new()`]
**Learning:** Full object serialization just to extract one property (like the class name string via `to_dict()['__class__']`) causes significant overhead because the engine processes date formatting and iterates all attributes needlessly.
**Action:** Use direct access methods `obj.__class__.__name__` whenever only the class name string is needed, especially in core data structures that run thousands of times.
