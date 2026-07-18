## 2024-10-24 - FileStorage Deletion O(N) Bottleneck
**Learning:** Python dictionary `in self.__objects.values()` does an O(N) linear scan, and then iterating over `items()` does another O(N) scan. This causes slow deletion when the application is managing many entries in JSON file storage.
**Action:** Replaced O(N) scans with an O(1) dictionary key lookup using `obj.__class__.__name__ + '.' + obj.id`.
