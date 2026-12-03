with open("sample.txt","r",encoding="utf-8") as f:
    print("Words:",len(f.read().split()))
