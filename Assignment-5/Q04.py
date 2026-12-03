with open("sample.txt","r",encoding="utf-8") as f:
    line=f.readline()
    while line:
        print(line,end="")
        line=f.readline()
