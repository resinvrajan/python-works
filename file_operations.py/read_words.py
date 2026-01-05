file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\file_operations.py\\words.txt"
fr=open(file_path,"r")
result=[]
for line in fr:
    line=line.rstrip("\n")
    word=line.replace(" ","")
    result.append(word)
print(result)