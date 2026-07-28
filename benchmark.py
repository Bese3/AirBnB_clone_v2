import time
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage

fs = FileStorage()
objs = [BaseModel() for _ in range(10000)]

start = time.time()
for obj in objs:
    fs.all().update({obj.to_dict()['__class__'] + '.' + obj.id: obj})
end = time.time()
print(f"With to_dict(): {end - start:.5f}s")

fs = FileStorage()
start = time.time()
for obj in objs:
    fs.all().update({obj.__class__.__name__ + '.' + obj.id: obj})
end = time.time()
print(f"With __class__.__name__: {end - start:.5f}s")
