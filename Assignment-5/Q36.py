with open("sample.txt","r",encoding="utf-8") as f:
    words=f.read().split()
print("Longest word:",max(words,key=len) if words else "No words")
