with open("file1.txt","r",encoding="utf-8") as f1: first=f1.read()
with open("file2.txt","r",encoding="utf-8") as f2: second=f2.read()
with open("merged.txt","w",encoding="utf-8") as out: out.write(first+"\n"+second)
print("Files merged.")
