text=input("Enter text to save: ")
with open("user_text.txt","w",encoding="utf-8") as f: f.write(text)
print("Saved.")
