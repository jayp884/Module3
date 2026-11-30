# File-Hashing-CLI

## 1. Project Overview

File Hashing CLI is a Python-based command-line tool that generates and compares file hashes to verify file integrity. The program allows users to select a hashing algorithm, display the generated hash, save it to a text file, and compare it with a previously saved hash to check whether the file contents have changed.

## 2. Features

- Supports MD5, SHA-1, SHA-256, and SHA-512.
- Uses SHA-256 as the default hashing algorithm.
- Generates and displays file hashes.
- Saves generated hashes to a specified text file.
- Compares hashes to verify file integrity.
- Detects changes in file contents.
- Processes large files in 4096-byte chunks.
- Prevents common accidental file overwrite scenarios.
- Handles file-related errors.
- Displays the algorithm, filename, and generated hash.
- Provides a command-line help menu.

## 3. Requirements

- Python 3.8 or higher.
- A command-line terminal such as PowerShell, CMD, or Bash.
- No external Python packages are required.

## 4. Imported Modules

### hashlib

The hashlib module is used to generate file hash values. It provides the hashing algorithms used in this project, including MD5, SHA-1, SHA-256, and SHA-512.

### argparse

The argparse module is used to accept and process command-line arguments. It allows users to specify the input file, hashing algorithm, output file, comparison file, and print option.

### pathlib

The pathlib module is used to work with file paths. The Path.resolve() method is used to compare absolute file paths and help prevent accidental overwriting of the original file or comparison file.

All three modules are included in the Python standard library, so no additional installation is required.

## 5. Project Files

- `file-hash.py` - Python script for generating and comparing hashes.
- `sample.txt` - Sample file used for testing the script.
- `README.md` - Information about the project and how to run it.

## 6. Command-Line Arguments

- `file` - Specify the file to be hashed.
- `-a` or `--algorithm` - Choose the hashing algorithm.
- `-s` or `--save` - Save the hash to a text file.
- `-c` or `--compare` - Compare the hash with a saved hash.
- `-p` or `--print` - Display the generated hash.
- `-h` or `--help` - Show available commands and their descriptions.

If no algorithm is specified, the program uses SHA-256 by default.

## 7. Usage Examples

### 7.1 Generate a hash using the default algorithm

```bash
python file-hash.py sample.txt
```

Output:

```text
Algorithm: sha256
File: sample.txt
Hash: b08022d315cf1eb12d2665bded0e6af40653c0a0be975232fb49bcbd021cfc36
```

### 7.2 Generate a hash using MD5

```bash
python file-hash.py sample.txt -a md5
```

### 7.3 Generate a hash using SHA-1

```bash
python file-hash.py sample.txt -a sha1
```

### 7.4 Generate a hash using SHA-512

```bash
python file-hash.py sample.txt -a sha512
```

### 7.5 Save the generated hash to a file

```bash
python file-hash.py sample.txt -s hashes.txt
```

Output:

```text
Hash saved to hashes.txt
```

### 7.6 Generate, save, and display the hash

```bash
python file-hash.py sample.txt -s hashes.txt -p
```

### 7.7 Compare a hash with a previously saved hash

```bash
python file-hash.py sample.txt -c hashes.txt
```

If the hashes match, the program displays:

```text
Hash Match: File integrity verified.
```

If the hashes do not match, the program displays:

```text
Hash Mismatch: File contents or hashing algorithm may differ.
```

The same hashing algorithm must be used when generating and comparing hash values.

### 7.8 Compare and display the generated hash

```bash
python file-hash.py sample.txt -c hashes.txt -p
```

### 7.9 Display the help menu

```bash
python file-hash.py --help
```

## 8. Error Handling

The program handles the following errors:

- File not found.
- Permission denied.
- Invalid values.
- Invalid hashing algorithms.
- Other file-related errors.
- Accidental overwriting of the original file.
- Accidental overwriting of the comparison file.

The program displays error messages to help users identify problems.

### Example: Missing file

```bash
python file-hash.py missing.txt
```

Output:

```text
Error: File not found - missing.txt
```

### Example: Original file overwrite protection

```bash
python file-hash.py sample.txt -s sample.txt
```

Output:

```text
Error: Cannot overwrite the original file.
```

### Example: Comparison file overwrite protection

```bash
python file-hash.py sample.txt -c hashes.txt -s hashes.txt
```

Output:

```text
Error: Cannot overwrite the comparison file.
```

### Example: Permission error

```bash
python file-hash.py .
```

Output on Windows:

```text
Error: Permission denied.
```

## 9. Large File Handling

Instead of reading the entire file into memory at once, the program reads files in chunks of 4096 bytes and updates the hash continuously.

This reduces memory usage and allows the program to process large files more efficiently.

The program was successfully tested using a 50 MiB file. The generated SHA-256 hash was also compared with the hash generated by the PowerShell Get-FileHash command, and both values matched.

## 10. Testing

I tested the program using different files, hashing algorithms, and command-line arguments to make sure the features worked correctly.

The following tests were performed:

- Generating hashes using all four hashing algorithms.
- Generating hashes using the default algorithm.
- Saving and displaying hashes.
- Comparing matching and non-matching hashes.
- Comparing and displaying hashes at the same time.
- Handling missing input and comparison files.
- Handling invalid hashing algorithms.
- Handling invalid output locations.
- Handling a directory as an input file.
- Preventing accidental overwriting of the original file.
- Preventing accidental overwriting of the comparison file.
- Detecting changes in file contents.
- Generating and comparing hashes for a 50 MiB file.
- Verifying the generated hash using PowerShell.
- Testing the command-line help menu.

All 21 planned functional tests passed successfully.

The general OSError handler was not tested separately.

## 11. Security Considerations

SHA-256 and SHA-512 are recommended for security-related file integrity verification.

MD5 and SHA-1 are included for compatibility and educational purposes because they are no longer considered secure against collision attacks.

A saved hash should come from a trusted source when it is used to verify file integrity.

## 12. GitHub Version Control

Git and GitHub were used to track changes during the development of this project.

Changes were committed and pushed after implementing and testing individual features.

The development history includes:

- Initial project setup.
- Sample file creation.
- Basic SHA-256 hashing.
- Reusable hashing function.
- Command-line argument implementation.
- Multiple hashing algorithm support.
- Hash saving functionality.
- Hash comparison functionality.
- Hash printing option.
- Error handling.
- File overwrite protection using pathlib.
- Large file handling using chunk-based reading.
- Improved output formatting.
- Code comments.

The commit history provides a record of the changes and improvements made while rebuilding the project in the Module3 repository.

## 13. Reflection

While working on this project, I learned how to use Python modules, handle files, work with command-line arguments, and handle errors.

One of the challenging parts was preventing important files from being overwritten. I learned how pathlib can be used to compare file paths and prevent accidental overwriting.

I also learned how reading files in smaller chunks can reduce memory usage when working with large files. I tested the program after adding different features to make sure they worked properly.

Using Git and GitHub helped me track changes and manage my project. I committed and pushed changes after completing different stages of the project.

Overall, this project helped me improve my Python programming, problem-solving, testing, and GitHub skills.

## Author

Jay Prakash Chaudhary

Mohawk College