import hashlib
import argparse
from pathlib import Path


# Generate the hash of a file
def generate_hash(file_path, algorithm):
    hash_object = hashlib.new(algorithm)

    # Read the file in chunks to reduce memory usage
    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            hash_object.update(chunk)

    return hash_object.hexdigest()


# Save the generated hash to a file
def save_hash(hash_value, output_file):
    with open(output_file, "w") as file:
        file.write(hash_value)


# Compare the generated hash with a saved hash
def compare_hash(hash_value, saved_file):
    with open(saved_file, "r") as file:
        saved_hash = file.read().strip()

    if hash_value == saved_hash:
        print("Hash Match: File integrity verified.")
    else:
        print("Hash Mismatch: File contents or hashing algorithm may differ.")


# Set up command-line arguments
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

parser.add_argument(
    "-c", "--compare",
    help="Compare the generated hash with a saved hash"
)

parser.add_argument(
    "-p", "--print",
    action="store_true",
    help="Print the generated hash to the terminal"
)

args = parser.parse_args()


# Process user arguments
try:
    # Prevent overwriting the original or comparison file
    if args.save:
        if Path(args.file).resolve() == Path(args.save).resolve():
            raise ValueError("Cannot overwrite the original file.")

        if args.compare:
            if Path(args.compare).resolve() == Path(args.save).resolve():
                raise ValueError("Cannot overwrite the comparison file.")

    # Generate the hash using the selected algorithm
    hash_value = generate_hash(args.file, args.algorithm)

    # Save the hash if requested
    if args.save:
        save_hash(hash_value, args.save)
        print(f"Hash saved to {args.save}")

    # Compare the hash if requested
    if args.compare:
        compare_hash(hash_value, args.compare)

    # Display the hash and file information
    if args.print or (not args.save and not args.compare):
        print("Algorithm:", args.algorithm)
        print("File:", args.file)
        print("Hash:", hash_value)

# Handle errors during file operations
except FileNotFoundError as e:
    print(f"Error: File not found - {e.filename}")

except PermissionError:
    print("Error: Permission denied.")

except ValueError as error:
    print("Error:", error)

except OSError as error:
    print("Error:", error)