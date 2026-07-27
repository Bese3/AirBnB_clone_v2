## 2024-05-24 - Avoiding Expensive Serialization for Attribute Access
**Learning:** In `FileStorage.new`, accessing the object's class name via `obj.to_dict()['__class__']` was causing an entire dictionary representation of the object to be built, dates parsed, and memory allocated, only for one attribute to be used. This is a common performance anti-pattern.
**Action:** Always prefer direct attribute access (e.g. `obj.__class__.__name__`) over full serialization when only specific values are needed.
