with open("aplus_demo.txt","a+",encoding="utf-8") as f:
    f.write("New appended text\n")
    f.seek(0)
    print(f.read())
