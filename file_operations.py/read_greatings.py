file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\file_operations.py\\greatings.txt"
fr=open(file_path,"r")
# for line in fr:
#     print(line)
st={line.rstrip("\n") for line in fr}
print(st)