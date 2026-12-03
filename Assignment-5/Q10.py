with open("sample.txt","r",encoding="utf-8") as f:
    for line in reversed(f.readlines()): print(line,end="")
