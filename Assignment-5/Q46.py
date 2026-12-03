import os
directory=input("Directory path (blank for current): ").strip() or "."
if os.path.isdir(directory):
    for filename in os.listdir(directory): print(filename)
else: print("Directory not found.")
