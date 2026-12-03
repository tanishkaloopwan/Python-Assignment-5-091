with open("sample.txt","r",encoding="utf-8") as f:
    print("Pointer position:",f.tell())
    f.read(5)
    print("After reading 5 characters:",f.tell())
