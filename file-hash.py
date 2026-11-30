import hashlib
import argparse

def generate_hash(file_path):
    with open(file_path, "rb") as file:
        data = file.read()
        return hashlib.sha256(data).hexdigest()

parser = argparse.ArgumentParser(
    description="File Hashing and Integrity Checker"
)

parser.add_argument("file", help="Path to the input file")

args = parser.parse_args()


hash_value = generate_hash(args.file)
print(hash_value)