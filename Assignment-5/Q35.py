word=input("Word to search: ")
with open("sample.txt","r",encoding="utf-8") as f: found=word.lower() in f.read().lower()
print("Word exists" if found else "Word not found")
