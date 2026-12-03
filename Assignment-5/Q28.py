with open("sample.txt","r",encoding="utf-8") as f:
    f.seek(5)
    print("Content from position 5:",f.read())
