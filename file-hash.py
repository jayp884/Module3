import hashlib

def generate_hash(file_path):
    with open(file_path, "rb") as file:
        data = file.read()
        return hashlib.sha256(data).hexdigest()

hash_value = generate_hash("sample.txt")
print(hash_value)