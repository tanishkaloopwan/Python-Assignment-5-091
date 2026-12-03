import os
old="rename_source_demo.txt"; new="renamed_demo.txt"
with open(old,"w",encoding="utf-8") as f: f.write("This is the renamed file.")
if os.path.exists(new): os.remove(new)
os.rename(old,new)
with open(new,"r",encoding="utf-8") as f: print(f.read())
