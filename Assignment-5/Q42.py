from pathlib import Path
path=Path(input("Enter file path: "))
if path.exists():
    print("Name:",path.name)
    print("Suffix:",path.suffix)
    print("Size:",path.stat().st_size,"bytes")
else: print("Path does not exist")
