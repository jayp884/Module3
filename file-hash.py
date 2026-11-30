import hashlib
import argparse

def generate_hash(file_path,algorithm):
    with open(file_path, "rb") as file:
        data = file.read()
        return hashlib.new(algorithm, data).hexdigest()

def save_hash(hash_value, output_file):
    with open(output_file, "w") as file:
        file.write(hash_value)

parser = argparse.ArgumentParser(
    description="File Hashing and Integrity Checker"
)

parser.add_argument("file", help="Path to the input file")

parser.add_argument(
    "-a", "--algorithm",
    choices=["md5", "sha1", "sha256", "sha512"],
    default="sha256",
    help="Select hashing algorithm"
)
parser.add_argument(
    "-s", "--save",
    help="Save the generated hash to a file"
)

args = parser.parse_args()


hash_value = generate_hash(args.file, args.algorithm)

if args.save:
    save_hash(hash_value, args.save)
    print(f"Hash saved to {args.save}")
else:
    print(hash_value)