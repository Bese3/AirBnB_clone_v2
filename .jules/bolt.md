## 2026-07-28 - [Serialization Performance]
**Learning:** Calling `to_dict()` on objects just to retrieve their class name creates a significant performance bottleneck due to full object serialization, making it ~6x slower.
**Action:** Use direct attribute access `__class__.__name__` instead of `to_dict()['__class__']` when only the class name is required.
