import os
name="delete_me_demo.txt"
with open(name,"w",encoding="utf-8") as f: f.write("Temporary file")
if os.path.isfile(name):
    os.remove(name); print("Demo file deleted.")
else: print("File not found.")
