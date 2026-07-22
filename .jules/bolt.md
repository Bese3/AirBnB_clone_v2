## 2024-07-22 - [Optimize BaseModel string conversion and to_dict]
**Learning:** [Extremely expensive string manipulations like `(str(type(self)).split('.')[-1]).split('\'')[0]` were used historically where a simple native O(1) `self.__class__.__name__` sufficed. Also, `.keys()` was unnecessarily used for dictionary lookups in serialization which is slower than simple `in dictionary` check.]
**Action:** [Always look out for manual string parsing of types and unnecessary dictionary `.keys()` calls in Python as simple low-hanging fruit for O(1) performance wins.]
