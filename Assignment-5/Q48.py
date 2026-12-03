import os
path=input("Enter path: ")
if os.path.exists(path):
    print("Exists: True")
    if os.path.isfile(path): print("Size:",os.path.getsize(path),"bytes")
else: print("Path does not exist")
