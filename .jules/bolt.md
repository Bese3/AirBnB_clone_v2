## 2024-05-24 - [Avoid Full Serialization for Single Attributes]
**Learning:** In `FileStorage.new()`, the `to_dict()` method was being called on every new object just to extract its class name (`obj.to_dict()['__class__']`). This resulted in a full dictionary copy of the object (including all attributes and datetime parsing).
**Action:** Always prefer direct attribute access like `obj.__class__.__name__` over parsing type strings from serialization methods when only needing a specific metadata field.
