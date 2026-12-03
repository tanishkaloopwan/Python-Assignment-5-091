with open("sample.txt","r",encoding="utf-8") as f:
    f.seek(10)
    print(f.read())
