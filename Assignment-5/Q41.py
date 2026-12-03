from pathlib import Path
path=Path(input("Enter file path: "))
print("File exists" if path.is_file() else "File does not exist")
