file_path="C:\\Users\\RABIN RESIN\\Desktop\\luminar\\development-journey\\python-works\\file_operations.py\\numbers.txt"
fr=open(file_path,"r")
odd_numbers=[]
even_numbers=[]
for line in fr:
    num=int(line.rstrip("\n"))
    if num%2==0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)
print(odd_numbers)
print(even_numbers)