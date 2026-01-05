file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\tasks\\8_11_2025\\file operation\\names.txt"
fr=open(file_path,"r")
for line in fr:
    line=line.rstrip("\n")
    print(line[0],line[-1])