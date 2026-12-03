with open("numbers.txt","w",encoding="utf-8") as f:
    f.write("\n".join(str(n) for n in range(1,101)))
print("Numbers 1 to 100 saved.")
