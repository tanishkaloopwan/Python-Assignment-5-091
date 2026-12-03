with open("mode_demo.txt","w",encoding="utf-8") as f: f.write("Created using write mode.\n")
with open("mode_demo.txt","a",encoding="utf-8") as f: f.write("Added using append mode.\n")
with open("mode_demo.txt","r",encoding="utf-8") as f: print(f.read())
