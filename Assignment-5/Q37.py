ch=input("Starting character: ")
with open("sample.txt","r",encoding="utf-8") as f:
    for line in f:
        if line.startswith(ch): print(line,end="")
