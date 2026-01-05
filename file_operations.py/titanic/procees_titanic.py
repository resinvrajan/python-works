file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\file_operations.py\\titanic\\dataset.csv"
fr=open(file_path,"r")
row=fr.readline()
print(row)
# for line in fr:
#     line=line.rstrip("\n")
#     name=line.split(",")[3].lstrip('"')
#     print(name)

for line in fr:
    lst=line.rstrip("\n").split(",")
    id=lst[0]
    survived=lst[1]
    pclass=lst[2]
    name=lst[3].lstrip('"')
    gender=lst[5]
    age=lst[6]
    sibsp=lst[7]
    parch=lst[8]
    fare=lst[10]
    cabin=lst[11]
    embarked=lst[12]
    
    print(name,gender,id)
