import uuid

#id = str(uuid.uuid4())
id = uuid.uuid4().hex
print(type(id))
print(len(id))