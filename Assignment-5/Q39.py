with open("sample.txt","r",encoding="utf-8") as f: text=f.read()
with open("reverse_chars.txt","w",encoding="utf-8") as f: f.write(text[::-1])
print("Reversed character copy created.")
