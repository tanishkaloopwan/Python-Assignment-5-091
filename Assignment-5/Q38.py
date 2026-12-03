with open("sample.txt","r",encoding="utf-8") as src:
    text=src.read().upper()
with open("uppercase_copy.txt","w",encoding="utf-8") as dst: dst.write(text)
print("Converted copy created.")
