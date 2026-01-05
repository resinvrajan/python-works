file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\tasks\\8_11_2025\\file operation\\numbers.txt"
fr=open(file_path,"r")
for line in fr:
    sum=0
    num=int(line.rstrip("\n"))
    for i in range(1,num):
        if num%i==0:
            sum+=i
    if num ==sum:
        print(num)
