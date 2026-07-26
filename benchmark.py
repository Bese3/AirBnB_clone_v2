import time
from models.base_model import BaseModel

def run_bench():
    obj = BaseModel()

    # Test 1
    start = time.perf_counter()
    for _ in range(100000):
        cls_name = obj.to_dict()['__class__']
    end = time.perf_counter()
    print(f"obj.to_dict()['__class__']: {end - start:.4f}s")

    # Test 2
    start = time.perf_counter()
    for _ in range(100000):
        cls_name = obj.__class__.__name__
    end = time.perf_counter()
    print(f"obj.__class__.__name__: {end - start:.4f}s")

run_bench()
