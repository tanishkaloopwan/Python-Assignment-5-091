import os
name="create_read_delete_demo.txt"
with open(name,"w",encoding="utf-8") as f: f.write("Temporary demonstration data.")
with open(name,"r",encoding="utf-8") as f: print("Contents:",f.read())
os.remove(name)
print("File closed and deleted:",not os.path.exists(name))
