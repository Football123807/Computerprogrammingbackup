import sys

if len(sys.argv) < 2:
    print("Error: no filename provided.")
    sys.exit(1)


filename = sys.argv[1]

try:
    with open(filename, 'r') as file_pointer:
        print(f"The file'{filename}' exists and can be opened")
except FileNotFoundError:
    print(f"The file '{filename}' does not exist and cannot be opened") 
except PermissionError:
    print(f"The file '{filename}' exists but cannot be opened due to permission issues")