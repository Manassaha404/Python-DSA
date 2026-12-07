# File Handling

# Theory:
# File handling lets a program read from and write to files on disk so data persists
# even after the program finishes running.
#
# In Python, files are opened with the built-in open(path, mode, encoding="utf-8") function.
#
# Common file modes:
# - "r" : Read (default). Raises FileNotFoundError if the file does not exist.
# - "w" : Write. Creates the file if missing, or OVERWRITES existing content.
# - "a" : Append. Creates the file if missing, or adds new data to the end.
# - "x" : Exclusive create. Raises FileExistsError if the file already exists.
# - "b" : Binary mode (e.g. "rb", "wb") for images, PDFs, or raw bytes.
# - "+" : Read and write together (e.g. "r+", "w+").
#
# Best practice — always use a `with` statement (context manager):
#   with open(...) as f:
#       ...
# It automatically closes the file when the block exits, even if an error occurs,
# preventing resource leaks and ensuring buffered writes are flushed to disk.

from pathlib import Path

sample_file = Path(__file__).parent / "sample.txt"


# 1. Writing to a file ("w" mode — creates or overwrites)

with open(sample_file, "w", encoding="utf-8") as f:
    f.write("Line 1: Hello, File Handling!\n")
    f.write("Line 2: Writing with Python.\n")


# 2. Appending to a file ("a" mode — adds to the end)

with open(sample_file, "a", encoding="utf-8") as f:
    f.write("Line 3: Appended line.\n")


# 3. Reading a file ("r" mode)

# 3a. Read the entire file as a single string
with open(sample_file, "r", encoding="utf-8") as f:
    content = f.read()
    print("--- Full Content ---")
    print(content.strip())

# 3b. Read line by line (memory-efficient for large files)
with open(sample_file, "r", encoding="utf-8") as f:
    print("--- Line by Line ---")
    for idx, line in enumerate(f, start=1):
        print(f"{idx}: {line.strip()}")

# 3c. Read all lines into a list
with open(sample_file, "r", encoding="utf-8") as f:
    lines = f.readlines()
    print("Total lines:", len(lines))  # Total lines: 3


# 4. Handling missing files & deleting a file safely

missing_file = Path(__file__).parent / "does_not_exist.txt"
try:
    with open(missing_file, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: File not found!")  # Error: File not found!

# Clean up the sample file created during this example
# if sample_file.exists():
#     sample_file.unlink()
#     print("Cleaned up sample.txt")
