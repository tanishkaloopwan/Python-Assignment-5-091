names=["Aman","Riya","Shivam","Neha","Rahul"]
with open("students.txt","w",encoding="utf-8") as f:
    for name in names: f.write(name+"\n")
print("Names written.")
