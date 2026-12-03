word=input("Word to count: ")
with open("sample.txt","r",encoding="utf-8") as f: words=f.read().lower().split()
print("Occurrences:",words.count(word.lower()))
