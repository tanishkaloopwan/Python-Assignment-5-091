text=input("Text to append: ")
with open("user_text.txt","a",encoding="utf-8") as f: f.write("\n"+text)
print("Appended.")
