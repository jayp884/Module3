import hashlib

with open("sample.txt", "rb") as file:
    data = file.read()
    hash_value = hashlib.sha256(data).hexdigest()

print(hash_value)