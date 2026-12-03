source="sample.txt"; destination="copy.txt"
with open(source,"r",encoding="utf-8") as src, open(destination,"w",encoding="utf-8") as dst:
    dst.write(src.read())
print("Copied contents.")
