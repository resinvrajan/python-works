file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\tasks\\8_11_2025\\file operation\\numbers.txt"
fr=open(file_path,"r")
for line in fr:
    num=int(line.rstrip("\n"))
    last_digit=num%10
    print(last_digit)


