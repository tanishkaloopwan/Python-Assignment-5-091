name=input("Name: "); roll=input("Roll number: "); marks=input("Marks: ")
with open("student_details.txt","w",encoding="utf-8") as f:
    f.write(f"Name: {name}\nRoll: {roll}\nMarks: {marks}\n")
print("Student details saved.")
