with open("sample.txt","r",encoding="utf-8") as f:
    text=f.read().lower()
print("Vowels:",sum(ch in "aeiou" for ch in text))
