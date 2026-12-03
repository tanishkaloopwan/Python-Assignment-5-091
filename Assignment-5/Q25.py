with open("wplus_demo.txt","w+",encoding="utf-8") as f:
    f.write("Write and read mode")
    f.seek(0)
    print(f.read())
