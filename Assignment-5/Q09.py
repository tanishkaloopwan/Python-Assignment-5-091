word=input("Word to find: ")
with open("sample.txt","r",encoding="utf-8") as f:
    for line in f:
        if word.lower() in line.lower(): print(line,end="")
