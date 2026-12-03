with open("sample.txt","r",encoding="utf-8") as f: text=f.read()
print("Uppercase:",sum(ch.isupper() for ch in text))
print("Lowercase:",sum(ch.islower() for ch in text))
