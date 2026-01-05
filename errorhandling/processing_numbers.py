file_path="python-works\\errorhandling\\numbers.txt"
# fr=open(file_path,"r",encoding="utf-8")
# numbers=[]
# for line in fr:
#         line=line.split("\n")
#     try:
        
#         num=int(line)
#         numbers.append(num)
#     except Exception as e:
#         continue
# even_numbers=[]
# for num in numbers:
    
#     if num%2==0:
#         even_numbers.append(num)
    
# print("sum = ",sum(even_numbers))
# print(numbers)
# print(even_numbers)
# even_num_count={num:even_numbers.count(num) for num in even_numbers}
# max_val=max(even_num_count.values())
# freq=[k for k,v in even_num_count.items() if v==max_val]
# print(freq)


fr = open(file_path,"r",encoding="utf-8")
numbers=[]
for line in fr:
    line=line.rstrip("\n")
    try:
        num=int(line)
        numbers.append(num)
    except Exception as e:
        continue    
print(numbers)
#number_lst = [line.rstrip("\n") for line in fr if line.rstrip("\n").isdigit()]
even_number_lst = [int(num) for (num) in numbers if int(num)%2==0]
print(sum(even_number_lst))
even_count ={num:even_number_lst.count(num) for num in even_number_lst}
print(even_count)