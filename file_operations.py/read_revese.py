file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\file_operations.py\\numbers.txt"
fr=open(file_path,"r")
result=[]
for line in fr:
    # num=(line.rstrip("\n"))
    # print(num[::-1])
    line=line.rstrip("\n")
    rev=line[::-1]
    result.append(rev)
print(result)
