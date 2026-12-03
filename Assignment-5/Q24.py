with open("rplus_demo.txt","w",encoding="utf-8") as f: f.write("Hello")
with open("rplus_demo.txt","r+",encoding="utf-8") as f:
    print("Read:",f.read())
    f.seek(0); f.write("Hi")
print("Updated file.")
